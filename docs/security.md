# Security

## Identity And Access

- Keycloak is the production identity provider.
- Services validate JWTs against the realm JWKS endpoint.
- Roles are enforced at route level with shared FastAPI dependencies.
- Local development can use `EWARDROBE_AUTH_MODE=dev` and `Bearer dev:<subject>:<roles>`.

## Roles

- `super_admin`
- `admin`
- `user`
- `moderator`
- `marketplace_seller`
- `ngo_partner`

`super_admin` inherits all roles. `admin` inherits operational roles and `user`. Specialist roles inherit `user`.

## Container Controls

- Backend containers run as a non-root user.
- Internal services are attached only to the private Docker network.
- NGINX is the only public API entrypoint in Compose.
- NGINX enables rate limiting and gzip compression.

## Validation Checklist

- Missing token returns `401`.
- Invalid or tampered token returns `401`.
- Valid token with wrong role returns `403`.
- Role-specific flows have tests for allowed and denied access.
- Secrets are injected through environment variables or Kubernetes Secrets.
- Images should be scanned by Trivy before promotion.
