$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$dockerDir = Join-Path $root "infra\\dify\\source\\docker"
$envFile = Join-Path $root "infra\\dify\\.env"

if (-not (Test-Path $dockerDir)) {
    throw "Dify docker directory not found: $dockerDir"
}

$env:DB_TYPE = "postgresql"
$env:VECTOR_STORE = "weaviate"
$env:COMPOSE_PROFILES = "postgresql,weaviate"

Set-Location $dockerDir
docker compose --env-file $envFile -p dify-local down
