from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import AnnotationRecord

router = APIRouter(prefix="/api/v1/grading", tags=["grading"])
settings = get_settings()

app = create_service_app(
    title="Grading Service",
    service_name="grading-service",
    description="Combines rule-based checks and LLM feedback to produce fine-grained annotations.",
    tags=["grading"],
)


@router.get("/tasks")
async def list_grading_tasks() -> dict:
    return ok(
        {
            "tasks": [
                {"grading_task_id": "grading-task-demo-001", "status": "queued"},
                {"grading_task_id": "grading-task-demo-002", "status": "completed"},
            ]
        }
    ).model_dump()


@router.get("/annotations")
async def list_annotations() -> dict:
    demo = [
        AnnotationRecord(
            anchor_id="code:main.java:12-14",
            error_type="logic_error",
            knowledge_node_code="java.inheritance",
            severity="high",
            comment="The override behavior is incorrect here.",
            suggestion="Check whether the parent method signature is matched exactly.",
        )
    ]
    return ok({"annotations": [item.model_dump() for item in demo]}).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.grading.main:app",
        default_port=settings.grading_port,
    )

