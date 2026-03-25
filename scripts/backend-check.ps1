param(
    [switch]$SkipSync
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$backendRoot = Join-Path $root "code\backend"

if (-not (Test-Path $backendRoot)) {
    throw "Backend directory not found: $backendRoot"
}

Push-Location $backendRoot
try {
    if (-not $SkipSync) {
        Write-Host "[1/3] Sync backend dependencies with uv..."
        & uv sync --python 3.12 --extra dev
    }

    Write-Host "[2/3] Run lint..."
    & uv run ruff check .

    Write-Host "[3/3] Run tests..."
    & uv run pytest
}
finally {
    Pop-Location
}

