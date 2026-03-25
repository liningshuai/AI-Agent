from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.common.dify import DifyApplicationConfig, DifyClient
from edu_agent_platform.contracts.classroom import (
    ClassroomChatRequest,
    ClassroomDispatchResult,
    ClassroomSessionRequest,
)

router = APIRouter(prefix="/api/v1/classroom", tags=["classroom"])
settings = get_settings()

app = create_service_app(
    title="Classroom Service",
    service_name="classroom-service",
    description="Bridge service for OpenMAIC runtime, Dify orchestration, and classroom metadata.",
    tags=["classroom"],
)


def build_dify_client() -> DifyClient:
    config = DifyApplicationConfig(
        base_url=settings.dify_base_url,
        api_key=settings.dify_api_key,
        classroom_app_id=settings.dify_classroom_app_id,
        teacher_report_app_id=settings.dify_teacher_report_app_id,
        exercise_app_id=settings.dify_exercise_app_id,
    )
    return DifyClient(config=config)


@router.get("/openmaic")
async def openmaic_status() -> dict:
    return ok({"openmaic_base_url": settings.openmaic_base_url, "mode": "bridge"}).model_dump()


@router.get("/orchestrator")
async def orchestrator_status() -> dict:
    return ok(
        {
            "provider": "dify",
            "base_url": settings.dify_base_url,
            "classroom_app_id": settings.dify_classroom_app_id,
            "teacher_report_app_id": settings.dify_teacher_report_app_id,
            "exercise_app_id": settings.dify_exercise_app_id,
            "asset_paths": {
                "classroom_chatflow": "code/dify/apps/classroom-chatflow.example.yml",
                "teacher_report_workflow": "code/dify/apps/teacher-report-workflow.example.yml",
                "exercise_agent": "code/dify/apps/exercise-agent.example.yml",
            },
        }
    ).model_dump()


@router.post("/sessions/start")
async def start_session(payload: ClassroomSessionRequest) -> dict:
    return ok(
        {
            "session_id": "classroom-session-demo-001",
            "status": "created",
            "course_id": payload.course_id,
            "user_id": payload.user_id,
            "mode": payload.mode,
            "orchestrator": "dify",
            "bridge_service": "classroom-service",
            "next_action": "route_to_openmaic_runtime",
        }
    ).model_dump()


@router.post("/chat/dispatch")
async def dispatch_chat(payload: ClassroomChatRequest) -> dict:
    dify_client = build_dify_client()
    dify_payload = dify_client.build_chat_payload(
        query=payload.message,
        user=payload.user_id,
        conversation_id=payload.session_id,
        inputs={
            "course_id": payload.course_id,
            "scene_mode": payload.scene_mode,
            "rendering": "openmaic" if payload.use_openmaic_rendering else "plain",
        },
    )
    result = ClassroomDispatchResult(session_id=payload.session_id)
    return ok(
        {
            "dispatch": result.model_dump(),
            "dify_request_preview": dify_payload.model_dump(),
            "openmaic_runtime": settings.openmaic_base_url,
            "bridge_flow": "openmaic -> classroom-service -> dify -> openmaic",
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.classroom.main:app",
        default_port=settings.classroom_port,
    )
