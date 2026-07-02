from pydantic import BaseModel
from datetime import datetime


class FeedbackBase(BaseModel):

    technical_score: float

    communication_score: float

    confidence_score: float

    grammar_score: float

    problem_solving_score: float

    overall_score: float

    strengths: str

    weaknesses: str

    ai_feedback: str


class FeedbackCreate(FeedbackBase):

    answer_id: int


class FeedbackResponse(FeedbackBase):

    id: int

    answer_id: int

    created_at: datetime

    class Config:

        from_attributes = True