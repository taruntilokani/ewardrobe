from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


class DonationCreate(BaseModel):
    clothing_item_ids: list[str]
    ngo_id: str


def configure_routes(router: APIRouter) -> None:
    @router.get("/ngos", tags=["donations"])
    async def ngos(_: Principal = Depends(require_roles(Role.USER))) -> dict[str, list[object]]:
        return {"items": []}

    @router.post("/donations", status_code=201, tags=["donations"])
    async def create_donation(
        payload: DonationCreate,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {"created": True, "donation": payload.model_dump(), "status": "scheduled"}

    @router.post("/ngos", status_code=201, tags=["ngo-admin"])
    async def create_ngo(
        name: str,
        _: Principal = Depends(require_roles(Role.NGO_PARTNER)),
    ) -> dict[str, str]:
        return {"name": name, "status": "pending_review"}


app = create_service_app("donation-service", configure_routes)

