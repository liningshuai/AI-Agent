from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings

router = APIRouter(prefix="/api/v1/gateway", tags=["gateway"])
settings = get_settings()

app = create_service_app(
    title="Gateway Service",
    service_name="gateway-service",
    description="Unified ingress for the education AI platform.",
    tags=["gateway"],
)


@router.get("/services")
async def list_services() -> dict:
    return ok(
        {
            "services": [
                "platform_adapter",
                "agent_studio",
                "agent_runtime",
                "knowledge",
                "assignment",
                "grading",
                "analytics",
                "exercise",
                "classroom",
            ]
        }
    ).model_dump()


@router.get("/overview")
async def overview() -> dict:
    return ok(
        {
            "student_entry": "/widget",
            "teacher_entry": "/admin",
            "middleware": {
                "postgres": settings.postgres_dsn,
                "redis": settings.redis_dsn,
                "rabbitmq": settings.rabbitmq_dsn,
                "minio": settings.minio_endpoint,
            },
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service("edu_agent_platform.services.gateway.main:app", default_port=settings.gateway_port)
