from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


class EventCreate(BaseModel):
    event_name: str
    properties: dict[str, object] = {}


def configure_routes(router: APIRouter) -> None:
    @router.post("/events", status_code=202, tags=["analytics"])
    async def capture_event(
        payload: EventCreate,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {"accepted": True, "event": payload.model_dump()}

    @router.get("/reports/recommendations", tags=["analytics"])
    async def recommendation_report(
        _: Principal = Depends(require_roles(Role.ADMIN)),
    ) -> dict[str, object]:
        return {"recommendations_served": 0, "average_score": None}


app = create_service_app("analytics-service", configure_routes)

