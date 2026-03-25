from pydantic import BaseModel, Field


class DifyApplicationConfig(BaseModel):
    base_url: str
    api_key: str = Field(default="", repr=False)
    classroom_app_id: str = ""
    teacher_report_app_id: str = ""
    exercise_app_id: str = ""


class DifyChatPayload(BaseModel):
    query: str
    user: str
    response_mode: str = "streaming"
    conversation_id: str | None = None
    inputs: dict[str, str] = Field(default_factory=dict)


class DifyWorkflowPayload(BaseModel):
    user: str
    response_mode: str = "blocking"
    inputs: dict[str, str] = Field(default_factory=dict)


class DifyClient:
    """A lightweight helper for building Dify-facing request payloads.

    This scaffold intentionally avoids hard-coding live network calls.
    The team can later extend this client to call `/chat-messages` or
    `/workflows/run` depending on the selected Dify app type.
    """

    def __init__(self, config: DifyApplicationConfig):
        self.config = config

    def build_chat_payload(
        self,
        *,
        query: str,
        user: str,
        conversation_id: str | None = None,
        inputs: dict[str, str] | None = None,
    ) -> DifyChatPayload:
        return DifyChatPayload(
            query=query,
            user=user,
            conversation_id=conversation_id,
            inputs=inputs or {},
        )

    def build_workflow_payload(
        self,
        *,
        user: str,
        inputs: dict[str, str] | None = None,
        response_mode: str = "blocking",
    ) -> DifyWorkflowPayload:
        return DifyWorkflowPayload(
            user=user,
            response_mode=response_mode,
            inputs=inputs or {},
        )
