from typing import Any

from pydantic import BaseModel, Field


class ApiEnvelope(BaseModel):
    success: bool = True
    message: str = "ok"
    data: dict[str, Any] = Field(default_factory=dict)


def ok(data: dict[str, Any] | None = None, message: str = "ok") -> ApiEnvelope:
    return ApiEnvelope(success=True, message=message, data=data or {})

