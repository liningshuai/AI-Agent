param(
    [string]$Version = "1.13.3"
)

$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$difyRoot = Join-Path $root "infra\\dify"
$sourceDir = Join-Path $difyRoot "source"
$dockerDir = Join-Path $sourceDir "docker"
$envTemplate = Join-Path $difyRoot ".env.example"
$envFile = Join-Path $difyRoot ".env"

if (-not (Test-Path $sourceDir)) {
    git clone --depth 1 --branch $Version https://github.com/langgenius/dify.git $sourceDir
}

if (-not (Test-Path $dockerDir)) {
    throw "Dify docker directory not found: $dockerDir"
}

if (-not (Test-Path $envFile)) {
    Copy-Item $envTemplate $envFile
}

$env:DEBUG = "false"
$env:FLASK_DEBUG = "false"
$env:DB_TYPE = "postgresql"
$env:VECTOR_STORE = "weaviate"
$env:COMPOSE_PROFILES = "postgresql,weaviate"

Set-Location $dockerDir
docker compose --env-file $envFile -p dify-local up -d

Write-Host ""
Write-Host "Dify is starting."
Write-Host "Console: http://127.0.0.1:8088"
Write-Host "API Base: http://127.0.0.1:8088/v1"
Write-Host "Init Password: Admin@20260326"
