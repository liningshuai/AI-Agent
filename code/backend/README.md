# Edu Agent Platform Backend

This folder contains the initial Python backend scaffold for the competition project.

## Stack

- Python 3.12
- `uv` for environment and dependency management
- FastAPI for service APIs
- One `uv`-managed monorepo for the initial implementation stage

## Service Layout

- `gateway`
- `platform_adapter`
- `agent_studio`
- `agent_runtime`
- `knowledge`
- `assignment`
- `grading`
- `analytics`
- `exercise`
- `classroom`

## Runtime Positioning

- `Dify` is used as the orchestration layer for classroom and agent flows.
- `OpenMAIC` remains the classroom runtime and rendering engine.
- `backend/classroom` acts as the bridge between OpenMAIC and Dify.
- The rest of the backend stays responsible for education-specific business logic.
- Dify app and tool assets live under `../dify/` and are versioned together with this backend.

## Quick Start

```powershell
cd backend
uv sync --python 3.12 --extra dev
```

Run a single service:

```powershell
uv run python -m uvicorn edu_agent_platform.services.gateway.main:app --reload --port 8000
uv run python -m uvicorn edu_agent_platform.services.grading.main:app --reload --port 8006
uv run python -m uvicorn edu_agent_platform.services.classroom.main:app --reload --port 8009
```

Run tests:

```powershell
uv run pytest
```

Run lint:

```powershell
uv run ruff check .
```

## Infrastructure

The scaffold includes `docker-compose.infrastructure.yml` for local middleware:

- PostgreSQL
- Redis
- RabbitMQ
- MinIO

Bring them up with:

```powershell
docker compose -f docker-compose.infrastructure.yml up -d
```

## Notes

- `classroom` is the bridge service for integrating `OpenMAIC Runtime + Dify Orchestrator`.
- The current endpoints are scaffold-level placeholders so the team can split work immediately.
- The next step should be database schema design plus concrete API contracts per module.
