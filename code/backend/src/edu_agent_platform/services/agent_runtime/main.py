from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import KnowledgeQueryRequest

router = APIRouter(prefix="/api/v1/agent-runtime", tags=["agent-runtime"])
settings = get_settings()

app = create_service_app(
    title="Agent Runtime Service",
    service_name="agent-runtime-service",
    description=(
        "Internal model capability layer for structured generation, "
        "provider routing, and backend-side AI tasks."
    ),
    tags=["agent-runtime"],
)


@router.post("/chat")
async def chat(payload: KnowledgeQueryRequest) -> dict:
    return ok(
        {
            "course_id": payload.course_id,
            "query": payload.query,
            "response": "Scaffold response from agent runtime.",
            "trace_id": "trace-demo-001",
            "positioning": "backend-internal-runtime",
        }
    ).model_dump()


@router.get("/providers")
async def providers() -> dict:
    return ok(
        {
            "providers": ["openai", "azure-openai", "qwen-compatible"],
            "orchestration_owner": "dify",
            "used_by": ["grading-service", "exercise-service", "dify-tools"],
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.agent_runtime.main:app",
        default_port=settings.agent_runtime_port,
    )
