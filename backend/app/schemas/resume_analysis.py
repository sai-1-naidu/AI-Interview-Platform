from pydantic import BaseModel
from typing import List

from app.schemas.resume import ResumeResponse


class ResumeAnalysis(BaseModel):

    ats_score: int

    missing_keywords: List[str]

    strengths: List[str]

    improvements: List[str]


class ResumeAnalysisResponse(BaseModel):

    resume: ResumeResponse

    analysis: ResumeAnalysis