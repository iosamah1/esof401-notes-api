from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_and_get_note():
    res_post = client.post("/notes/2?text=Deploy+with+Docker")
    assert res_post.status_code == 200
    res_get = client.get("/notes")
    assert "2" in str(res_get.json()["notes"])