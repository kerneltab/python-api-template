from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_courses() -> None:
    response = client.get("/courses")
    assert response.status_code == 200
    ids = {course["id"] for course in response.json()}
    assert ids == {"cs101", "math220", "phys150"}


def test_missing_course() -> None:
    response = client.get("/courses/missing")
    assert response.status_code == 404


def test_waitlist_adds_student() -> None:
    response = client.post("/courses/math220/waitlist", json={"student": "sam"})
    assert response.status_code == 200
    assert "sam" in response.json()["waitlist"]
