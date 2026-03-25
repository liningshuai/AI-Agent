from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "dev"
    app_host: str = "127.0.0.1"
    default_reload: bool = True
    log_level: str = "INFO"

    gateway_port: int = 8000
    platform_adapter_port: int = 8001
    agent_studio_port: int = 8002
    agent_runtime_port: int = 8003
    knowledge_port: int = 8004
    assignment_port: int = 8005
    grading_port: int = 8006
    analytics_port: int = 8007
    exercise_port: int = 8008
    classroom_port: int = 8009

    postgres_dsn: str = "postgresql://postgres:postgres@127.0.0.1:5432/edu_agent"
    redis_dsn: str = "redis://127.0.0.1:6379/0"
    rabbitmq_dsn: str = "amqp://guest:guest@127.0.0.1:5672/"
    minio_endpoint: str = "http://127.0.0.1:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"

    openai_api_key: str = ""
    openmaic_base_url: str = "http://127.0.0.1:3000"
    dify_base_url: str = "http://127.0.0.1:8088/v1"
    dify_api_key: str = ""
    dify_classroom_app_id: str = ""
    dify_teacher_report_app_id: str = ""
    dify_exercise_app_id: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
