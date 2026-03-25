from typing import Literal

from pydantic import BaseModel, Field


class AgentTemplateSummary(BaseModel):
    code: str
    name: str
    supported_modalities: list[str] = Field(default_factory=list)
    orchestrator: Literal["dify"] = "dify"
    dify_app_type: Literal["agent", "chatflow", "workflow"] = "chatflow"
    dify_asset_path: str = ""


class KnowledgeQueryRequest(BaseModel):
    course_id: str
    query: str
    top_k: int = 5


class AnnotationRecord(BaseModel):
    anchor_id: str
    error_type: str
    knowledge_node_code: str
    severity: Literal["low", "medium", "high"]
    comment: str
    suggestion: str


class SubmissionRecord(BaseModel):
    assignment_id: str
    student_id: str
    attachment_names: list[str] = Field(default_factory=list)


class StudentProfile(BaseModel):
    student_id: str
    course_mastery: float = 0.0
    cross_course_skills: dict[str, float] = Field(default_factory=dict)
    risk_level: Literal["low", "medium", "high"] = "low"


class ExerciseRecommendation(BaseModel):
    student_id: str
    knowledge_points: list[str] = Field(default_factory=list)
    recommended_count: int = 3
