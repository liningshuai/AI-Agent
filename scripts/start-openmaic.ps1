param(
    [string]$PackageManager = "pnpm",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$projectRoot = Join-Path $root "code\OpenMAIC-main"
$command = "$PackageManager dev"

if (-not (Test-Path $projectRoot)) {
    throw "OpenMAIC directory not found: $projectRoot"
}

if ($DryRun) {
    Write-Output ("cd `"$projectRoot`"; " + $command)
    exit 0
}

Push-Location $projectRoot
try {
    Write-Host "Starting OpenMAIC dev server with $PackageManager..."
    & $PackageManager "dev"
}
finally {
    Pop-Location
}

