"""
Automated API tests.

These tests verify that the FastAPI endpoints:
- return the expected status codes,
- return structured JSON,
- validate incorrect input correctly.
"""

from fastapi.testclient import TestClient

from app.main import app


# Create a test client for the FastAPI application.
client = TestClient(app)


def test_health_endpoint():
    """
    Test GET /health.

    The health endpoint must return:
    - status
    - version
    - timestamp
    """

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "ok"
    assert "version" in data
    assert "timestamp" in data


def test_chat_endpoint():
    """
    Test POST /chat with a valid message.
    """

    response = client.post(
        "/chat",
        json={
            "message": "Hello FastAPI"
        },
    )

    assert response.status_code == 200

    data = response.json()

    # The API must return a structured response.
    assert "answer" in data
    assert "metadata" in data

    # Placeholder implementation does not call an AI model.
    assert data["metadata"]["ai_model_called"] is False


def test_quiz_validation():
    """
    Test that /quiz rejects more than 20 questions.

    Pydantic should return HTTP 422.
    """

    response = client.post(
        "/quiz",
        json={
            "topic": "Python",
            "number_of_questions": 21,
        },
    )

    assert response.status_code == 422