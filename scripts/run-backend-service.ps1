param(
    [ValidateSet("gateway", "platform_adapter", "agent_studio", "agent_runtime", "knowledge", "assignment", "grading", "analytics", "exercise", "classroom")]
    [string]$Service = "gateway",
    [switch]$NoReload,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$backendRoot = Join-Path $root "code\backend"

$serviceMap = @{
    "gateway" = @{
        Module = "edu_agent_platform.services.gateway.main:app"
        Port = 8000
    }
    "platform_adapter" = @{
        Module = "edu_agent_platform.services.platform_adapter.main:app"
        Port = 8001
    }
    "agent_studio" = @{
        Module = "edu_agent_platform.services.agent_studio.main:app"
        Port = 8002
    }
    "agent_runtime" = @{
        Module = "edu_agent_platform.services.agent_runtime.main:app"
        Port = 8003
    }
    "knowledge" = @{
        Module = "edu_agent_platform.services.knowledge.main:app"
        Port = 8004
    }
    "assignment" = @{
        Module = "edu_agent_platform.services.assignment.main:app"
        Port = 8005
    }
    "grading" = @{
        Module = "edu_agent_platform.services.grading.main:app"
        Port = 8006
    }
    "analytics" = @{
        Module = "edu_agent_platform.services.analytics.main:app"
        Port = 8007
    }
    "exercise" = @{
        Module = "edu_agent_platform.services.exercise.main:app"
        Port = 8008
    }
    "classroom" = @{
        Module = "edu_agent_platform.services.classroom.main:app"
        Port = 8009
    }
}

if (-not (Test-Path $backendRoot)) {
    throw "Backend directory not found: $backendRoot"
}

$entry = $serviceMap[$Service]
$arguments = @(
    "run",
    "python",
    "-m",
    "uvicorn",
    $entry.Module,
    "--host",
    "127.0.0.1",
    "--port",
    $entry.Port.ToString()
)

if (-not $NoReload) {
    $arguments += "--reload"
}

if ($DryRun) {
    Write-Output ("uv " + ($arguments -join " "))
    exit 0
}

Push-Location $backendRoot
try {
    Write-Host "Starting backend service '$Service' on port $($entry.Port)..."
    & uv @arguments
}
finally {
    Pop-Location
}

