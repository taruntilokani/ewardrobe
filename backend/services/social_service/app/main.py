from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


class CommentCreate(BaseModel):
    target_id: str
    body: str


def configure_routes(router: APIRouter) -> None:
    @router.get("/feed", tags=["social"])
    async def feed(_: Principal = Depends(require_roles(Role.USER))) -> dict[str, list[object]]:
        return {"items": []}

    @router.post("/follow/{user_id}", tags=["social"])
    async def follow(
        user_id: str,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, str]:
        return {"following": user_id}

    @router.post("/comments", tags=["social"])
    async def comment(
        payload: CommentCreate,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {"created": True, "comment": payload.model_dump()}

    @router.post("/moderation/hide/{content_id}", tags=["moderation"])
    async def hide_content(
        content_id: str,
        _: Principal = Depends(require_roles(Role.MODERATOR)),
    ) -> dict[str, str]:
        return {"hidden": content_id}


app = create_service_app("social-service", configure_routes)

