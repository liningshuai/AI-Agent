param(
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$composeFile = Join-Path $root "code\backend\docker-compose.infrastructure.yml"
$command = "docker compose -f `"$composeFile`" down"

if ($DryRun) {
    Write-Output $command
    exit 0
}

Write-Host "Stopping local infrastructure..."
& docker compose -f $composeFile down

