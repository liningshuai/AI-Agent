from collections.abc import Iterable

import uvicorn
from fastapi import FastAPI

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.config import get_settings


def create_service_app(
    *,
    title: str,
    service_name: str,
    description: str,
    tags: Iterable[str] | None = None,
) -> FastAPI:
    app = FastAPI(
        title=title,
        description=description,
        version="0.1.0",
        openapi_tags=[
            {"name": tag, "description": f"{tag} service endpoints"} for tag in tags or []
        ],
    )

    @app.get("/", tags=["system"])
    async def root() -> dict:
        return ok(
            {
                "service": service_name,
                "stage": "scaffold",
                "docs": "/docs",
            }
        ).model_dump()

    @app.get("/health", tags=["system"])
    async def health() -> dict:
        settings = get_settings()
        return ok(
            {
                "service": service_name,
                "status": "healthy",
                "env": settings.app_env,
            }
        ).model_dump()

    return app


def run_service(app_path: str, *, default_port: int) -> None:
    settings = get_settings()
    uvicorn.run(
        app_path,
        host=settings.app_host,
        port=default_port,
        reload=settings.default_reload and settings.app_env == "dev",
    )
