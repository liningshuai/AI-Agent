from typing import Literal

from pydantic import BaseModel, Field


class ClassroomSessionRequest(BaseModel):
    course_id: str
    user_id: str
    role: Literal["student", "teacher"] = "student"
    mode: Literal["qa", "lecture", "pbl"] = "qa"


class ClassroomChatRequest(BaseModel):
    course_id: str
    user_id: str
    session_id: str
    message: str
    orchestrator: Literal["dify"] = "dify"
    scene_mode: Literal["qa", "lecture", "pbl"] = "qa"
    use_openmaic_rendering: bool = True


class ClassroomDispatchResult(BaseModel):
    session_id: str
    orchestrator: Literal["dify"] = "dify"
    target_app_type: Literal["agent", "chatflow", "workflow"] = "chatflow"
    next_action: str = Field(
        default="forward_to_openmaic_runtime",
        description="What the classroom bridge should do after the orchestration step.",
    )

