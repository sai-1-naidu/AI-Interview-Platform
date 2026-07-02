from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AnswerBase(BaseModel):

    answer_text: Optional[str] = None

    transcript: Optional[str] = None

    audio_path: Optional[str] = None

    time_taken: int = 0


class AnswerCreate(AnswerBase):

    question_id: int


class AnswerResponse(AnswerBase):

    id: int

    technical_score: float

    communication_score: float

    confidence_score: float

    grammar_score: float

    overall_score: float

    created_at: datetime

    class Config:

        from_attributes = True