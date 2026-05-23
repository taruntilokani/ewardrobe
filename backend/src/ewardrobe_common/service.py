from collections.abc import Callable

from fastapi import APIRouter, FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

from ewardrobe_common.config import get_settings


REQUEST_COUNTER = Counter(
    "ewardrobe_service_requests_total",
    "Requests served by E-Wardrobe services.",
    ["service"],
)


def create_service_app(service_name: str, configure_routes: Callable[[APIRouter], None]) -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=f"E-Wardrobe {service_name.replace('-', ' ').title()}",
        version="0.1.0",
        docs_url="/docs",
        openapi_url="/openapi.json",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    router = APIRouter()
    configure_routes(router)
    app.include_router(router)

    @app.middleware("http")
    async def count_requests(request, call_next):
        REQUEST_COUNTER.labels(service=service_name).inc()
        return await call_next(request)

    @app.get("/health/live", tags=["health"])
    async def live() -> dict[str, str]:
        return {"status": "alive", "service": service_name}

    @app.get("/health/ready", tags=["health"])
    async def ready() -> dict[str, str]:
        return {"status": "ready", "service": service_name}

    @app.get("/metrics", include_in_schema=False)
    async def metrics() -> Response:
        return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

    return app

