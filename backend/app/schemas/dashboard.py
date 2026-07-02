from pydantic import BaseModel
from typing import Optional, List


class RecentInterview(BaseModel):
    id: int
    date: str
    domain: str
    difficulty: str
    score: float
    status: str


class DashboardBase(BaseModel):
    total_interviews: int = 0
    average_score: float = 0
    coding_score: float = 0
    aptitude_score: float = 0
    communication_score: float = 0
    ats_score: float = 0
    current_rank: str = "Beginner"
    interview_streak: int = 0
    total_questions_answered: int = 0
    ai_recommendation: str = ""


class DashboardUpdate(BaseModel):
    total_interviews: Optional[int] = None
    average_score: Optional[float] = None
    coding_score: Optional[float] = None
    aptitude_score: Optional[float] = None
    communication_score: Optional[float] = None
    ats_score: Optional[float] = None
    current_rank: Optional[str] = None
    interview_streak: Optional[int] = None
    total_questions_answered: Optional[int] = None
    ai_recommendation: Optional[str] = None


class DashboardResponse(DashboardBase):
    resume_uploaded: bool
    accuracy: float
    recent_interviews: List[RecentInterview]