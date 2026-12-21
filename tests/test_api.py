from fastapi.testclient import TestClient
from API.main import app

client = TestClient(app)


def test_get_classes():
    response = client.get("/classes")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_get_class_summary():
    response = client.get("/classes/1/summary")

    assert response.status_code == 200
    assert response.json()["class_id"] == 1
    assert response.json()["student_count"] > 0

def test_get_class_summary_invalid_id():
    response = client.get("/classes/9999/summary")

    assert response.status_code == 404
    assert response.json()["detail"] == "Class not found"

def test_get_class_trend():
    response = client.get("/classes/1/trend")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_get_class_topics():
    response = client.get("/classes/1/topics")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

