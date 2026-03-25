from typing import Literal

from pydantic import BaseModel, Field


class LaunchContext(BaseModel):
    platform: Literal["chaoxing", "dingtalk", "mock"]
    external_user_id: str
    external_course_id: str
    role: Literal["student", "teacher", "admin"] = "student"
    tenant_id: str = "demo-campus"


class LaunchContextResolved(BaseModel):
    internal_user_id: str
    internal_course_id: str
    widget_token: str = Field(description="Temporary token for the embed widget.")

