from fastapi.testclient import TestClient

from vercel_app import app


def test_vercel_asgi_entrypoint_serves_gradio_config() -> None:
    response = TestClient(app).get("/config")

    assert response.status_code == 200
    assert response.json()["title"] == "AI Quiz Generator & Evaluator"
