from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


class NotificationSend(BaseModel):
    user_id: str
    channel: str
    title: str
    body: str


def configure_routes(router: APIRouter) -> None:
    @router.get("/notifications", tags=["notifications"])
    async def notifications(_: Principal = Depends(require_roles(Role.USER))) -> dict[str, list[object]]:
        return {"items": []}

    @router.post("/notifications/send", tags=["notifications"])
    async def send_notification(
        payload: NotificationSend,
        _: Principal = Depends(require_roles(Role.ADMIN)),
    ) -> dict[str, object]:
        return {"queued": True, "notification": payload.model_dump()}


app = create_service_app("notification-service", configure_routes)

