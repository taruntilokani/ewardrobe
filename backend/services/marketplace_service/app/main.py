from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


class ListingCreate(BaseModel):
    clothing_item_id: str
    price_cents: int = Field(gt=0)
    mode: str = Field(pattern="^(rent|sell)$")


def configure_routes(router: APIRouter) -> None:
    @router.get("/listings", tags=["marketplace"])
    async def listings(_: Principal = Depends(require_roles(Role.USER))) -> dict[str, list[object]]:
        return {"items": []}

    @router.post("/listings", status_code=201, tags=["marketplace"])
    async def create_listing(
        payload: ListingCreate,
        _: Principal = Depends(require_roles(Role.MARKETPLACE_SELLER)),
    ) -> dict[str, object]:
        return {"created": True, "listing": payload.model_dump(), "payment_status": "pending_provider"}

    @router.post("/rentals/{listing_id}", tags=["marketplace"])
    async def rent_listing(
        listing_id: str,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, str]:
        return {"rental": listing_id, "status": "reserved"}


app = create_service_app("marketplace-service", configure_routes)

