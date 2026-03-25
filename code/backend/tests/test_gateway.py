from fastapi.testclient import TestClient

from edu_agent_platform.services.gateway.main import app


def test_gateway_health() -> None:
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["service"] == "gateway-service"
