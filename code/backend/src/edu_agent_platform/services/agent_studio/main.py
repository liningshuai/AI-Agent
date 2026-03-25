from fastapi import APIRouter

from edu_agent_platform.common.api import ok
from edu_agent_platform.common.app import create_service_app, run_service
from edu_agent_platform.common.config import get_settings
from edu_agent_platform.contracts.teaching import AgentTemplateSummary

router = APIRouter(prefix="/api/v1/agent-studio", tags=["agent-studio"])
settings = get_settings()

app = create_service_app(
    title="Agent Studio Service",
    service_name="agent-studio-service",
    description="Manages course agent templates, Dify app bindings, prompts, tools, and rubrics.",
    tags=["agent-studio"],
)


@router.get("/templates")
async def list_templates() -> dict:
    templates = [
        AgentTemplateSummary(
            code="java-course-agent",
            name="Java Course Agent",
            supported_modalities=["text", "code", "document"],
            dify_app_type="chatflow",
            dify_asset_path="code/dify/apps/classroom-chatflow.example.yml",
        ),
        AgentTemplateSummary(
            code="excel-lab-agent",
            name="Excel Lab Agent",
            supported_modalities=["text", "document", "image"],
            dify_app_type="agent",
            dify_asset_path="code/dify/apps/exercise-agent.example.yml",
        ),
    ]
    return ok({"templates": [item.model_dump() for item in templates]}).model_dump()


@router.get("/instances")
async def list_instances() -> dict:
    return ok(
        {
            "instances": [
                {
                    "course_id": "java-101",
                    "agent_code": "java-course-agent",
                    "status": "draft",
                    "orchestrator": "dify",
                    "dify_app_type": "chatflow",
                    "dify_asset_path": "code/dify/apps/classroom-chatflow.example.yml",
                },
                {
                    "course_id": "excel-201",
                    "agent_code": "excel-lab-agent",
                    "status": "active",
                    "orchestrator": "dify",
                    "dify_app_type": "agent",
                    "dify_asset_path": "code/dify/apps/exercise-agent.example.yml",
                },
            ]
        }
    ).model_dump()


@router.get("/bindings")
async def list_bindings() -> dict:
    return ok(
        {
            "orchestrator": "dify",
            "apps": [
                {
                    "name": "classroom-chatflow",
                    "app_type": "chatflow",
                    "asset_path": "code/dify/apps/classroom-chatflow.example.yml",
                },
                {
                    "name": "teacher-report-workflow",
                    "app_type": "workflow",
                    "asset_path": "code/dify/apps/teacher-report-workflow.example.yml",
                },
                {
                    "name": "exercise-agent",
                    "app_type": "agent",
                    "asset_path": "code/dify/apps/exercise-agent.example.yml",
                },
            ],
            "tools": [
                "code/dify/tools/knowledge-service.openapi.json",
                "code/dify/tools/grading-service.openapi.json",
                "code/dify/tools/analytics-service.openapi.json",
                "code/dify/tools/exercise-service.openapi.json",
            ],
        }
    ).model_dump()


app.include_router(router)


def run() -> None:
    run_service(
        "edu_agent_platform.services.agent_studio.main:app",
        default_port=settings.agent_studio_port,
    )
