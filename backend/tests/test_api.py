
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_execute_roundtable_endpoint():
    response = client.post(
        "/roundtables/execute",
        json={
            "topic": "How can a dental clinic increase patient appointments?",
            "tier": "discover",
            "business_name": "Sample Dental Clinic",
            "business_context": "A small dental clinic in Bengaluru",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "completed"
    assert len(data["roundtable_results"]["specialist_outputs"]) == 2
    assert data["roundtable_results"]["critic_output"]["agent_name"] == "Critic Agent"
    assert data["roundtable_results"]["synthesis_output"]["agent_name"] == "Synthesizer Agent"
