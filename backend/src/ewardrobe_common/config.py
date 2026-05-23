from functools import lru_cache
from typing import Literal

from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="EWARDROBE_", extra="ignore")

    service_name: str = "ewardrobe-service"
    environment: Literal["local", "test", "staging", "production"] = "local"
    log_level: str = "INFO"

    database_url: str = "postgresql+asyncpg://ewardrobe:ewardrobe@postgres:5432/ewardrobe"
    redis_url: str = "redis://redis:6379/0"

    minio_endpoint: str = "http://minio:9000"
    minio_bucket: str = "wardrobe-images"

    auth_mode: Literal["keycloak", "dev"] = "keycloak"
    keycloak_realm_url: AnyHttpUrl | str = (
        "http://keycloak:8080/realms/ewardrobe"
    )
    keycloak_audience: str = "ewardrobe-api"
    jwt_algorithm: str = "RS256"
    dev_jwt_secret: str = Field(default="change-me-only-for-local-dev", min_length=16)

    allowed_origins: list[str] = ["http://localhost:8080", "http://localhost:3000"]


@lru_cache
def get_settings() -> Settings:
    return Settings()

