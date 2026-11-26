from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_and_list_tasks():
    create_res = client.post(
        "/tasks",
        json={"title": "Test CI Pipeline"}
    )

    assert create_res.status_code == 201

    list_res = client.get("/tasks")

    assert list_res.status_code == 200

    assert any(
        task["title"] == "Test CI Pipeline"
        for task in list_res.json()
    )
