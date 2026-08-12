"""Quiz API routes."""

from fastapi import APIRouter

from app.models.schemas import QuizQuestion, QuizRequest, QuizResponse

router = APIRouter(prefix="/quiz", tags=["Quiz"])


@router.post("", response_model=QuizResponse)
def quiz(request: QuizRequest) -> QuizResponse:
    """Generate deterministic beginner-friendly placeholder questions."""
    questions = [
        QuizQuestion(
            question=f"What is one important concept in {request.topic}?",
            options=["Definition", "Unrelated topic", "Random value", "None"],
            answer="Definition",
        )
        for _ in range(request.number_of_questions)
    ]

    return QuizResponse(topic=request.topic, questions=questions)
