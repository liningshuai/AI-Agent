from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import StudentProfile

router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])
settings = get_settings()

app = create_service_app(
    title="Analytics Service",
    service_name="analytics-service",
    description="Computes learning events, mastery, risk alerts, and class insights.",
    tags=["analytics"],
)


@router.get("/students/{student_id}/profile")
async def get_student_profile(student_id: str) -> dict:
    profile = StudentProfile(
        student_id=student_id,
        course_mastery=0.67,
        cross_course_skills={
            "logic_analysis": 0.72,
            "problem_decomposition": 0.58,
            "error_fixing": 0.61,
        },
        risk_level="medium",
    )
    return ok({"profile": profile.model_dump()}).model_dump()


@router.get("/classes/{class_id}/insights")
async def get_class_insights(class_id: str) -> dict:
    return ok(
        {
            "class_id": class_id,
            "common_errors": ["missing object encapsulation", "incorrect Excel formula reference"],
            "high_risk_students": 6,
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.analytics.main:app",
        default_port=settings.analytics_port,
    )

