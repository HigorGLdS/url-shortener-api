from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_client_url():
    response = client.post("/shorten", json={
        "url": "https://google.com"
    })

    assert response.status_code == 200
    assert "short_url" in response.json()
