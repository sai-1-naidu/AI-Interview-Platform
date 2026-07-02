from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class QuestionBase(BaseModel):

    question_text: str

    question_type: str

    difficulty: str

    expected_answer: Optional[str] = None

    generated_by_ai: bool = False


class QuestionCreate(QuestionBase):

    interview_id: int


class QuestionResponse(QuestionBase):

    id: int

    interview_id: int

    created_at: datetime

    class Config:

        from_attributes = True