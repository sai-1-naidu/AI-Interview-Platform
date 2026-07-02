from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class InterviewBase(BaseModel):

    domain_id: int

    difficulty_id: int

    interview_type_id: int

    duration: int


class InterviewCreate(InterviewBase):

    pass


class InterviewUpdate(BaseModel):

    status: Optional[str] = None

    score: Optional[float] = None


class InterviewResponse(InterviewBase):

    id: int

    user_id: int

    status: str

    score: float

    started_at: datetime

    ended_at: Optional[datetime]

    class Config:

        from_attributes = True