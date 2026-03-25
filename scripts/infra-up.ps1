param(
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$composeFile = Join-Path $root "code\backend\docker-compose.infrastructure.yml"
$command = "docker compose -f `"$composeFile`" up -d"

if ($DryRun) {
    Write-Output $command
    exit 0
}

Write-Host "Starting local infrastructure..."
& docker compose -f $composeFile up -d

