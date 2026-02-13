from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_process_endpoint():
    response = client.post("/process", json=[1, 2, 3])
    assert response.status_code == 200
    assert response.json()["mean"] == 2.0
