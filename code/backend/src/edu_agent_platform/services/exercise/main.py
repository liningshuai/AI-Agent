from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import ExerciseRecommendation

router = APIRouter(prefix="/api/v1/exercise", tags=["exercise"])
settings = get_settings()

app = create_service_app(
    title="Exercise Service",
    service_name="exercise-service",
    description="Retrieves or generates incremental practice items for weak knowledge points.",
    tags=["exercise"],
)


@router.post("/recommendations")
async def recommend(payload: ExerciseRecommendation) -> dict:
    return ok(
        {
            "student_id": payload.student_id,
            "recommendations": [
                {
                    "question_id": "practice-001",
                    "knowledge_point": "java.inheritance",
                    "difficulty": "medium",
                    "reason": "Repeated mistakes in method override annotations.",
                }
            ],
        }
    ).model_dump()


@router.get("/question-bank")
async def question_bank_status() -> dict:
    return ok(
        {
            "status": "placeholder",
            "strategy": "retrieve-first-generate-fallback",
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.exercise.main:app",
        default_port=settings.exercise_port,
    )
