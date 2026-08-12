"""Pydantic request and response schemas used by the API."""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Validate a chat request."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="The user's message.",
    )


class ChatResponse(BaseModel):
    """Structured chat response."""

    answer: str
    metadata: dict


class QuizRequest(BaseModel):
    """Validate quiz generation parameters."""

    topic: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="The topic for the quiz.",
    )
    number_of_questions: int = Field(
        5,
        ge=1,
        le=20,
        description="Number of questions to generate (1-20).",
    )


class QuizQuestion(BaseModel):
    """One multiple-choice quiz question."""

    question: str
    options: list[str]
    answer: str


class QuizResponse(BaseModel):
    """Structured quiz response."""

    topic: str
    questions: list[QuizQuestion]


class SummariseRequest(BaseModel):
    """Validate summarisation parameters."""

    text: str = Field(
        ...,
        min_length=10,
        max_length=10000,
        description="Text to summarise.",
    )
    max_bullets: int = Field(
        3,
        ge=1,
        le=10,
        description="Maximum number of summary bullets (1-10).",
    )


class SummariseResponse(BaseModel):
    """Structured summary response."""

    summary: list[str]
    bullet_count: int
