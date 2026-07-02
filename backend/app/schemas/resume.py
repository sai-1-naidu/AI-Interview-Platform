from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ResumeBase(BaseModel):
    file_name: str
    file_path: str
    file_size: Optional[int] = None
    ats_score: Optional[int] = 0


class ResumeCreate(ResumeBase):
    user_id: int


class ResumeUpdate(BaseModel):
    ats_score: Optional[int] = None


class ResumeResponse(ResumeBase):
    id: int
    user_id: int
    upload_date: datetime

    class Config:
        from_attributes = True