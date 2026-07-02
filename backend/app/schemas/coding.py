from pydantic import BaseModel

class CodeRequest(BaseModel):
    question_id: int
    language: str
    code: str
    question: str | None = None
    