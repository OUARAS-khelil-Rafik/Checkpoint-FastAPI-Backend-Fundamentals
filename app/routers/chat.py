"""Chat API routes."""

from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    """
    Return a deterministic placeholder answer.

    Replace this function later with a real AI service call.
    """
    return ChatResponse(
        answer=f"Placeholder response: you said '{request.message}'",
        metadata={
            "mode": "placeholder",
            "ai_model_called": False,
        },
    )
