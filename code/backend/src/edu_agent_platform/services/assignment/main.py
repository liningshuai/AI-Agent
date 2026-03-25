from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import SubmissionRecord

router = APIRouter(prefix="/api/v1/assignment", tags=["assignment"])
settings = get_settings()

app = create_service_app(
    title="Assignment Service",
    service_name="assignment-service",
    description="Publishes assignments, receives submissions, and triggers grading workflows.",
    tags=["assignment"],
)


@router.get("/assignments")
async def list_assignments() -> dict:
    return ok(
        {
            "assignments": [
                {"assignment_id": "java-hw-01", "course_id": "java-101", "type": "homework"},
                {"assignment_id": "excel-lab-01", "course_id": "excel-201", "type": "lab"},
            ]
        }
    ).model_dump()


@router.post("/submissions")
async def create_submission(payload: SubmissionRecord) -> dict:
    return ok(
        {
            "submission": payload.model_dump(),
            "grading_task_id": "grading-task-demo-001",
            "status": "queued",
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.assignment.main:app",
        default_port=settings.assignment_port,
    )

