from functools import lru_cache
from typing import Literal

from pydantic import Field, PostgresDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "Enterprise AI Assistant"
    app_env: Literal["development", "test", "staging", "production"] = "development"
    app_debug: bool = False
    app_api_v1_prefix: str = "/api/v1"
    app_secret_key: SecretStr = Field(default=SecretStr("change-this-before-any-networked-use"))
    app_allowed_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "enterprise_ai"
    postgres_user: str = "enterprise_ai"
    postgres_password: SecretStr = Field(default=SecretStr("change-me"))

    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: SecretStr = Field(default=SecretStr("change-me"))

    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    qdrant_api_key: SecretStr | None = None

    minio_endpoint: str = "localhost:9000"
    minio_external_endpoint: str = "http://localhost:9000"
    minio_root_user: str = "minioadmin"
    minio_root_password: SecretStr = Field(default=SecretStr("change-me-now"))
    minio_bucket: str = "enterprise-ai-documents"

    @property
    def allowed_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.app_allowed_origins.split(",")
            if origin.strip()
        ]

    @property
    def postgres_dsn(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.postgres_user,
                password=self.postgres_password.get_secret_value(),
                host=self.postgres_host,
                port=self.postgres_port,
                path=f"{self.postgres_db}",
            )
        )

    @property
    def redis_url(self) -> str:
        return (
            f"redis://:{self.redis_password.get_secret_value()}@"
            f"{self.redis_host}:{self.redis_port}/0"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
