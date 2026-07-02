from app.ai.gemini_service import GeminiService
from app.ai.speech_service import SpeechService
from app.services.interview_service import InterviewService
from fastapi import APIRouter,UploadFile, File, Depends
from sqlalchemy.orm import Session

from pydantic import BaseModel

from app.services.interview_flow import InterviewFlow
from app.ai.tts_service import TTSService
from app.database.database import get_db
from app.services.interview_service import InterviewService

router = APIRouter(
    prefix="/live",
    tags=["Nihaa Interview"]
)


class StartInterview(BaseModel):

    domain: str

    difficulty: str


@router.post("/start")
def start(
    domain: str,
    difficulty: str,
    db: Session = Depends(get_db)
):
    session = InterviewService.create_session(
        db=db,
        domain=domain,
        difficulty=difficulty
    )

    result = InterviewFlow.start_interview(
        domain=domain,
        difficulty=difficulty
    )

    audio = TTSService.text_to_speech(
        result["intro"] + " " + result["question"],
        "question1.mp3"
    )

    result["audio"] = audio.replace("\\", "/")
    result["interview_id"] = session.id

    return result
@router.post("/answer")
def submit_answer(
    question: str,
    file: UploadFile = File(...)
):

    transcript = SpeechService.speech_to_text(file)

    evaluation = GeminiService.evaluate_answer(
        question,
        transcript
    )

    return {
        "transcript": transcript,
        "evaluation": evaluation
    }
@router.post("/next")
def next_question(
    previous_question: str,
    candidate_answer: str
):
    result = InterviewFlow.next_question(
        previous_question=previous_question,
        candidate_answer=candidate_answer
    )
    if "intro" not in result or "question" not in result:
        return {"error": "Invalid response from AI service.", 
                "gemini_response": result}
    audio = TTSService.text_to_speech(
        result["intro"] + " " + result["question"],
        "question_next.mp3"
    )

    result["audio"] = audio.replace("\\", "/")

    return result
@router.post("/end")
def end_interview(summary: str):
    feedback = InterviewFlow.end_interview(summary)

    return feedback

