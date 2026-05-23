from fastapi import APIRouter, Depends, File, UploadFile

from ewardrobe_common.auth import Principal, Role, require_roles
from ewardrobe_common.service import create_service_app


def configure_routes(router: APIRouter) -> None:
    @router.post("/images/analyze", tags=["images"])
    async def analyze_image(
        image: UploadFile = File(...),
        _: Principal = Depends(require_roles(Role.USER)),
    ) -> dict[str, object]:
        return {
            "filename": image.filename,
            "content_type": image.content_type,
            "dominant_colors": ["#222222", "#f2f2f2"],
            "detected_category": "top",
            "model": "rule-based-placeholder",
        }


app = create_service_app("image-processing-service", configure_routes)

