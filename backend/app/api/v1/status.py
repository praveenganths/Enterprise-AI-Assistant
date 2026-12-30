from fastapi import APIRouter, Request

router = APIRouter(prefix="/status", tags=["status"])


@router.get("")
async def application_status(request: Request) -> dict[str, str]:
    return {
        "name": request.app.state.settings.app_name,
        "version": "0.1.0",
        "environment": request.app.state.settings.app_env,
    }
