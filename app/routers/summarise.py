"""Text summarisation API routes."""

from fastapi import APIRouter

from app.models.schemas import SummariseRequest, SummariseResponse

router = APIRouter(prefix="/summarise", tags=["Summarise"])


@router.post("", response_model=SummariseResponse)
def summarise(request: SummariseRequest) -> SummariseResponse:
    """
    Return a simple placeholder summary.

    The implementation deliberately avoids an external AI model.
    """
    sentences = [
        part.strip()
        for part in request.text.replace("\n", ".").split(".")
        if part.strip()
    ]

    bullets = sentences[: request.max_bullets]

    if not bullets:
        bullets = [request.text[:200].strip()]

    return SummariseResponse(
        summary=bullets,
        bullet_count=len(bullets),
    )
