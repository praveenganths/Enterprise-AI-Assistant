import asyncpg
import httpx
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from redis.asyncio import Redis

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
async def liveness(request: Request) -> dict[str, str]:
    return {
        "status": "alive",
        "environment": request.app.state.settings.app_env,
    }


@router.get("/ready", response_model=None)
async def readiness(request: Request) -> dict[str, object] | JSONResponse:
    settings = request.app.state.settings
    checks: dict[str, bool] = {}

    try:
        asyncpg_dsn = settings.postgres_dsn.replace(
            "postgresql+asyncpg://",
            "postgresql://",
        )
        connection = await asyncpg.connect(
            asyncpg_dsn,
            timeout=2,
        )
        await connection.execute("SELECT 1")
        await connection.close()
        checks["postgres"] = True
    except Exception:
        checks["postgres"] = False

    try:
        redis = Redis.from_url(settings.redis_url, socket_timeout=2)
        await redis.ping()
        await redis.aclose()
        checks["redis"] = True
    except Exception:
        checks["redis"] = False

    async with httpx.AsyncClient(timeout=2.0) as client:
        try:
            response = await client.get(f"http://{settings.qdrant_host}:{settings.qdrant_port}/healthz")
            checks["qdrant"] = response.status_code == 200
        except Exception:
            checks["qdrant"] = False

        try:
            response = await client.get(f"http://{settings.minio_endpoint}/minio/health/live")
            checks["minio"] = response.status_code == 200
        except Exception:
            checks["minio"] = False

    payload: dict[str, object] = {
        "status": "ready" if all(checks.values()) else "degraded",
        "checks": checks,
    }
    if all(checks.values()):
        return payload
    return JSONResponse(status_code=503, content=payload)
