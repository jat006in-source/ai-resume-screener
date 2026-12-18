from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_rejects_bad_file_type():
    r = client.post(
        "/match",
        files={"resume": ("a.txt", b"hello", "text/plain")},
        data={"job_description": "Python developer"},
    )
    assert r.status_code == 400