from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import KnowledgeQueryRequest

router = APIRouter(prefix="/api/v1/knowledge", tags=["knowledge"])
settings = get_settings()

app = create_service_app(
    title="Knowledge Service",
    service_name="knowledge-service",
    description=(
        "Handles course knowledge nodes, cross-course skills, retrieval, "
        "and Dify-facing knowledge tool data."
    ),
    tags=["knowledge"],
)


@router.get("/nodes")
async def list_nodes(course_id: str = "java-101") -> dict:
    return ok(
        {
            "course_id": course_id,
            "nodes": [
                {"code": "java.class", "name": "Class and Object"},
                {"code": "java.inheritance", "name": "Inheritance"},
            ],
            "cross_course_skills": ["logic_analysis", "problem_decomposition", "error_fixing"],
            "dify_tool_spec": "code/dify/tools/knowledge-service.openapi.json",
        }
    ).model_dump()


@router.post("/query")
async def query_knowledge(payload: KnowledgeQueryRequest) -> dict:
    return ok(
        {
            "course_id": payload.course_id,
            "query": payload.query,
            "results": [
                {
                    "chunk_id": "chunk-001",
                    "score": 0.95,
                    "snippet": "Classes are blueprints of objects.",
                }
            ],
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.knowledge.main:app",
        default_port=settings.knowledge_port,
    )
