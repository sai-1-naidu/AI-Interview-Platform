from pydantic import BaseModel

class VoiceRequest(BaseModel):
    interview_id: int
    question_id: int
    transcript: str
    question: str