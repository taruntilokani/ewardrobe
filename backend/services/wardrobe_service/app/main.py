from fastapi import APIRouter, Depends

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.models import ClothingCategory, ClothingItem
from ewardrobe_common.service import create_service_app


def configure_routes(router: APIRouter) -> None:
    @router.get("/clothes", response_model=list[ClothingItem], tags=["wardrobe"])
    async def list_clothes(_: Principal = Depends(require_roles(Role.USER))) -> list[ClothingItem]:
        return []

    @router.post("/clothes", response_model=ClothingItem, status_code=201, tags=["wardrobe"])
    async def add_clothing(
        item: ClothingItem,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> ClothingItem:
        return item

    @router.get("/categories", tags=["wardrobe"])
    async def categories(_: Principal = Depends(require_roles(Role.USER))) -> list[str]:
        return [category.value for category in ClothingCategory]

    @router.post("/outfits/favorites", tags=["wardrobe"])
    async def favorite_outfit(
        item_ids: list[str],
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {"favorite": True, "item_ids": item_ids}


app = create_service_app("wardrobe-service", configure_routes)

