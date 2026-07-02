import os
import shutil

from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.ai.speech_service import SpeechService
from app.ai.gemini_service import GeminiService

from app.schemas.voice import VoiceRequest
from app.schemas.answer import AnswerCreate

from app.services.answer_service import AnswerService
from app.services.feedback_service import FeedbackService
from app.services.interview_service import InterviewService

from fastapi.responses import FileResponse
from app.ai.tts_service import TTSService

import uuid

router = APIRouter(
    prefix="/voice",
    tags=["Voice"]
)

UPLOAD_FOLDER = "uploads/audio"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@router.post("/transcribe")
def transcribe_audio(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    transcript = SpeechService.speech_to_text(file_path)

    return {
        "transcript": transcript
    }


@router.post("/evaluate")
def evaluate_audio(
    request: VoiceRequest,
    db: Session = Depends(get_db)
):

    ai_result = GeminiService.evaluate_answer(
        question=request.question,
        answer=request.transcript
    )

    answer = AnswerService.save_answer(
        db=db,
        question_id=request.question_id,
        transcript=request.transcript
    )

    feedback = FeedbackService.create_feedback(
        db=db,
        answer_id=answer.id,
        ai_result=ai_result
    )

    InterviewService.finish_interview(
        db=db,
        interview_id=request.interview_id,
        score=ai_result.get("overall_score", 0)
    )

    return {
        "answer_id": answer.id,
        "feedback_id": feedback.id,
        "technical_score": feedback.technical_score,
        "communication_score": feedback.communication_score,
        "confidence_score": feedback.confidence_score,
        "grammar_score": feedback.grammar_score,
        "overall_score": feedback.overall_score,
        "strengths": feedback.strengths,
        "weaknesses": feedback.weaknesses,
        "feedback": feedback.ai_feedback
    }
@router.post("/speak")
def speak(text: str):

    filename = f"{uuid.uuid4()}.mp3"

    filepath = TTSService.text_to_speech(
        text=text,
        filename=filename
    )

    return FileResponse(
        filepath,
        media_type="audio/mpeg",
        filename=filename
    )