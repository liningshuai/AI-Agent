SHELL := powershell.exe
.SHELLFLAGS := -NoProfile -Command

SERVICE ?= gateway

.PHONY: help infra-up infra-down dify-up dify-down dify-ps backend-sync backend-test backend-lint backend-check backend-run backend-gateway backend-grading backend-classroom openmaic-dev

help:
	Write-Host "Available targets:"
	Write-Host "  make infra-up            # Start PostgreSQL, Redis, RabbitMQ, MinIO"
	Write-Host "  make infra-down          # Stop local middleware"
	Write-Host "  make dify-up             # Start local Dify with Docker Compose"
	Write-Host "  make dify-down           # Stop local Dify stack"
	Write-Host "  make dify-ps             # Show local Dify container status"
	Write-Host "  make backend-sync        # Install backend dependencies with uv"
	Write-Host "  make backend-test        # Run backend tests"
	Write-Host "  make backend-lint        # Run backend lint"
	Write-Host "  make backend-check       # Sync + lint + test"
	Write-Host "  make backend-run SERVICE=gateway"
	Write-Host "  make backend-gateway     # Start gateway service"
	Write-Host "  make backend-grading     # Start grading service"
	Write-Host "  make backend-classroom   # Start classroom bridge service"
	Write-Host "  make openmaic-dev        # Start OpenMAIC dev server"

infra-up:
	powershell -ExecutionPolicy Bypass -File .\scripts\infra-up.ps1

infra-down:
	powershell -ExecutionPolicy Bypass -File .\scripts\infra-down.ps1

dify-up:
	powershell -ExecutionPolicy Bypass -File .\scripts\dify-up.ps1

dify-down:
	powershell -ExecutionPolicy Bypass -File .\scripts\dify-down.ps1

dify-ps:
	powershell -ExecutionPolicy Bypass -File .\scripts\dify-ps.ps1

backend-sync:
	Set-Location 'code/backend'; uv sync --python 3.12 --extra dev

backend-test:
	Set-Location 'code/backend'; uv run pytest

backend-lint:
	Set-Location 'code/backend'; uv run ruff check .

backend-check:
	powershell -ExecutionPolicy Bypass -File .\scripts\backend-check.ps1

backend-run:
	powershell -ExecutionPolicy Bypass -File .\scripts\run-backend-service.ps1 -Service $(SERVICE)

backend-gateway:
	powershell -ExecutionPolicy Bypass -File .\scripts\run-backend-service.ps1 -Service gateway

backend-grading:
	powershell -ExecutionPolicy Bypass -File .\scripts\run-backend-service.ps1 -Service grading

backend-classroom:
	powershell -ExecutionPolicy Bypass -File .\scripts\run-backend-service.ps1 -Service classroom

openmaic-dev:
	powershell -ExecutionPolicy Bypass -File .\scripts\start-openmaic.ps1
