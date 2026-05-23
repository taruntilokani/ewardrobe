from fastapi.testclient import TestClient

from ewardrobe_common.config import get_settings
from services.marketplace_service.app.main import app as marketplace_app
from services.user_service.app.main import app as user_app


def test_health_endpoint_is_public() -> None:
    client = TestClient(user_app)

    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json()["service"] == "user-service"


def test_marketplace_listing_requires_seller_role(monkeypatch) -> None:
    monkeypatch.setenv("EWARDROBE_AUTH_MODE", "dev")
    get_settings.cache_clear()
    client = TestClient(marketplace_app)

    response = client.post(
        "/listings",
        headers={"Authorization": "Bearer dev:demo:user"},
        json={"clothing_item_id": "item-1", "price_cents": 2500, "mode": "sell"},
    )

    assert response.status_code == 403


def test_marketplace_seller_can_create_listing(monkeypatch) -> None:
    monkeypatch.setenv("EWARDROBE_AUTH_MODE", "dev")
    get_settings.cache_clear()
    client = TestClient(marketplace_app)

    response = client.post(
        "/listings",
        headers={"Authorization": "Bearer dev:demo:marketplace_seller"},
        json={"clothing_item_id": "item-1", "price_cents": 2500, "mode": "sell"},
    )

    assert response.status_code == 201
