from app.core.config import Settings


def test_settings_defaults_to_development():
    settings = Settings(app_env="development")

    assert settings.app_env == "development"
    assert settings.postgres_port == 5432
    assert settings.redis_port == 6379
    assert settings.postgres_dsn.startswith("postgresql+asyncpg://")
