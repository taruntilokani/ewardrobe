from fastapi import APIRouter, Depends

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.models import OutfitRecommendation, OutfitRecommendationRequest
from ewardrobe_common.service import create_service_app


def configure_routes(router: APIRouter) -> None:
    @router.post(
        "/recommendations/daily",
        response_model=OutfitRecommendation,
        tags=["recommendations"],
    )
    async def daily_recommendation(
        payload: OutfitRecommendationRequest,
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> OutfitRecommendation:
        rationale = ["occasion match"]
        if payload.weather:
            rationale.append(f"weather-aware: {payload.weather}")
        if payload.style_preferences:
            rationale.append("style preferences considered")
        return OutfitRecommendation(title=f"{payload.occasion.title()} outfit", score=0.72, rationale=rationale)

    @router.post("/recommendations/style-score", tags=["recommendations"])
    async def style_score(
        item_ids: list[str],
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {"score": 0.68, "item_ids": item_ids, "signals": ["color harmony", "category balance"]}


app = create_service_app("recommendation-service", configure_routes)

