import os
import tempfile
import pytest
from fastapi.testclient import TestClient

os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mkdtemp()}/test_course.db"

from app.main import app  # noqa: E402
from app.config import settings  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_public_course_info(client):
    r = client.get("/api/course/public")
    assert r.status_code == 200
    data = r.json()
    assert len(data["curriculum"]) == 6
    assert len(data["case_studies"]) == 3
    assert data["cohort"]["brand_en"]


def test_public_enrollment_and_admin_workflow(client):
    # Public student submits registration
    r = client.post(
        "/api/enrollments",
        json={
            "full_name": "Layla Hassan",
            "email": "layla@example.com",
            "phone": "+965 6000 1234",
            "country": "Kuwait",
            "preferred_lang": "ar",
            "experience_level": "complete_beginner",
            "goal": "Build a clinic booking system",
        },
    )
    assert r.status_code == 201
    created = r.json()
    assert created["status"] == "new"

    # Admin logs in
    login = client.post(
        "/api/auth/login",
        json={"email": settings.admin_email, "password": settings.admin_password},
    )
    assert login.status_code == 200
    admin_headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    # Admin lists and updates status
    listing = client.get("/api/admin/enrollments", headers=admin_headers)
    assert listing.status_code == 200
    assert listing.json()["summary"]["total"] >= 4

    patch = client.patch(
        f"/api/admin/enrollments/{created['id']}",
        json={"status": "confirmed", "notes": "Confirmed over WhatsApp"},
        headers=admin_headers,
    )
    assert patch.status_code == 200
    assert patch.json()["status"] == "confirmed"

    # Admin exports CSV
    csv_res = client.get("/api/admin/enrollments/export.csv", headers=admin_headers)
    assert csv_res.status_code == 200
    assert "layla@example.com" in csv_res.text


def test_student_portal_progress_and_downloads(client):
    login = client.post(
        "/api/auth/login",
        json={
            "email": settings.demo_student_email,
            "password": settings.demo_student_password,
        },
    )
    assert login.status_code == 200
    headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    # Student cannot access admin routes
    assert client.get("/api/admin/enrollments", headers=headers).status_code == 403

    # Student fetches portal content
    portal = client.get("/api/course/portal", headers=headers)
    assert portal.status_code == 200
    assert len(portal.json()["prompts"]) == 6
    assert len(portal.json()["setup_guides"]) == 4

    # Student toggles progress
    p = client.post("/api/progress/s3", json={"completed": True}, headers=headers)
    assert p.status_code == 200
    assert "s3" in p.json()["completed_sessions"]

    # Student downloads syllabus
    dl = client.get("/api/course/download/syllabus-ar", headers=headers)
    assert dl.status_code == 200
    assert "مهندس البرمجيات الذكي" in dl.text
