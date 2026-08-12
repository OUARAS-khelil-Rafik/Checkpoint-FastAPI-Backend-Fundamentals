"""
FastAPI Backend Fundamentals
Main application entry point.

This project intentionally uses placeholder logic so the API can be tested
without requiring an external AI provider or API key.
"""

from datetime import datetime, timezone

from fastapi import FastAPI

from app.routers import chat, quiz, summarise

APP_VERSION = "1.0.0"

app = FastAPI(
    title="Backend Fundamentals with FastAPI",
    description=(
        "A beginner-friendly FastAPI backend exposing health, chat, quiz, "
        "and summarisation endpoints."
    ),
    version=APP_VERSION,
)

# Register feature routers.
app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(summarise.router)


@app.get("/health", tags=["Health"])
def health() -> dict:
    """
    Return basic API health information.

    Important: this endpoint does NOT call an AI model.
    """
    return {
        "status": "ok",
        "version": APP_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
