from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.platform import LaunchContext, LaunchContextResolved

router = APIRouter(prefix="/api/v1/platform-adapter", tags=["platform-adapter"])
settings = get_settings()

app = create_service_app(
    title="Platform Adapter Service",
    service_name="platform-adapter-service",
    description="Resolves launch context from Chaoxing, DingTalk, or local mock portals.",
    tags=["platform-adapter"],
)


@router.post("/launch-context/resolve")
async def resolve_launch_context(payload: LaunchContext) -> dict:
    resolved = LaunchContextResolved(
        internal_user_id=f"{payload.platform}-{payload.external_user_id}",
        internal_course_id=f"{payload.platform}-{payload.external_course_id}",
        widget_token="demo-widget-token",
    )
    return ok({"launch_context": resolved.model_dump()}).model_dump()


@router.get("/supported-platforms")
async def supported_platforms() -> dict:
    return ok({"platforms": ["chaoxing", "dingtalk", "mock"]}).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.platform_adapter.main:app",
        default_port=settings.platform_adapter_port,
    )

