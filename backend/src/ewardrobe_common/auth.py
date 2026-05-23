from collections.abc import Iterable
from enum import Enum
from typing import Any

import httpx
from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from pydantic import BaseModel, EmailStr, Field

from ewardrobe_common.config import Settings, get_settings


class Role(str, Enum):
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"
    MARKETPLACE_SELLER = "marketplace_seller"
    NGO_PARTNER = "ngo_partner"


ROLE_ORDER: dict[Role, set[Role]] = {
    Role.SUPER_ADMIN: {
        Role.SUPER_ADMIN,
        Role.ADMIN,
        Role.MODERATOR,
        Role.MARKETPLACE_SELLER,
        Role.NGO_PARTNER,
        Role.USER,
    },
    Role.ADMIN: {Role.ADMIN, Role.MODERATOR, Role.MARKETPLACE_SELLER, Role.NGO_PARTNER, Role.USER},
    Role.MODERATOR: {Role.MODERATOR, Role.USER},
    Role.MARKETPLACE_SELLER: {Role.MARKETPLACE_SELLER, Role.USER},
    Role.NGO_PARTNER: {Role.NGO_PARTNER, Role.USER},
    Role.USER: {Role.USER},
}


class Principal(BaseModel):
    subject: str
    email: EmailStr | None = None
    roles: set[Role] = Field(default_factory=lambda: {Role.USER})
    claims: dict[str, Any] = Field(default_factory=dict)


bearer_scheme = HTTPBearer(auto_error=False)


def _extract_roles(claims: dict[str, Any], audience: str) -> set[Role]:
    raw_roles: set[str] = set(claims.get("roles", []))
    realm_access = claims.get("realm_access") or {}
    raw_roles.update(realm_access.get("roles", []))

    resource_access = claims.get("resource_access") or {}
    client_roles = resource_access.get(audience) or {}
    raw_roles.update(client_roles.get("roles", []))

    roles = {Role(role) for role in raw_roles if role in Role._value2member_map_}
    return roles or {Role.USER}


async def _fetch_keycloak_key(token: str, settings: Settings) -> dict[str, Any]:
    header = jwt.get_unverified_header(token)
    key_id = header.get("kid")
    jwks_url = f"{str(settings.keycloak_realm_url).rstrip('/')}/protocol/openid-connect/certs"
    async with httpx.AsyncClient(timeout=5.0) as client:
        response = await client.get(jwks_url)
        response.raise_for_status()
    for key in response.json().get("keys", []):
        if key.get("kid") == key_id:
            return key
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token signing key was not found",
    )


def _decode_dev_token(token: str, settings: Settings) -> dict[str, Any]:
    if token.startswith("dev:"):
        _, subject, *rest = token.split(":")
        roles = rest[0].split(",") if rest and rest[0] else [Role.USER.value]
        return {"sub": subject, "roles": roles}
    return jwt.decode(
        token,
        settings.dev_jwt_secret,
        algorithms=["HS256"],
        audience=settings.keycloak_audience,
    )


async def get_current_principal(
    credentials: HTTPAuthorizationCredentials | None = Security(bearer_scheme),
    settings: Settings = Depends(get_settings),
) -> Principal:
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing bearer token",
        )

    token = credentials.credentials
    try:
        if settings.auth_mode == "dev":
            claims = _decode_dev_token(token, settings)
        else:
            key = await _fetch_keycloak_key(token, settings)
            claims = jwt.decode(
                token,
                key,
                algorithms=[settings.jwt_algorithm],
                audience=settings.keycloak_audience,
                issuer=str(settings.keycloak_realm_url).rstrip("/"),
            )
    except (JWTError, httpx.HTTPError, ValueError) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid bearer token",
        ) from exc

    subject = claims.get("sub")
    if not subject:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token subject is missing",
        )

    return Principal(
        subject=str(subject),
        email=claims.get("email"),
        roles=_extract_roles(claims, settings.keycloak_audience),
        claims=claims,
    )


def has_role(principal: Principal, allowed_roles: Iterable[Role]) -> bool:
    expanded_roles = set().union(*(ROLE_ORDER.get(role, {role}) for role in principal.roles))
    return bool(expanded_roles.intersection(set(allowed_roles)))


def require_roles(*allowed_roles: Role):
    async def dependency(principal: Principal = Depends(get_current_principal)) -> Principal:
        if not has_role(principal, allowed_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient role for this operation",
            )
        return principal

    return dependency

