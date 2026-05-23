from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.models import Privacy, UserProfile
from ewardrobe_common.service import create_service_app


class PreferencesUpdate(BaseModel):
    display_name: str | None = None
    privacy: Privacy | None = None
    preferred_styles: list[str] = []


def configure_routes(router: APIRouter) -> None:
    @router.get("/me", response_model=UserProfile, tags=["users"])
    async def me(principal: Principal = Depends(require_roles(Role.USER))) -> UserProfile:
        return UserProfile(display_name=principal.email or principal.subject)

    @router.put("/me/preferences", response_model=UserProfile, tags=["users"])
    async def update_preferences(
        payload: PreferencesUpdate,
        principal: Principal = Depends(require_roles(Role.USER)),
    ) -> UserProfile:
        return UserProfile(
            display_name=payload.display_name or principal.email or principal.subject,
            privacy=payload.privacy or Privacy.PRIVATE,
            preferred_styles=payload.preferred_styles,
        )

    @router.get("/admin/users", tags=["admin"])
    async def list_users(_: Principal = Depends(require_roles(Role.ADMIN))) -> dict[str, list[str]]:
        return {"users": []}


app = create_service_app("user-service", configure_routes)

