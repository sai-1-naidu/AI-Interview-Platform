import os
import whisper

from app.ai.gemini_service import GeminiService


class SpeechService:

    # Load Whisper model once
    model = whisper.load_model("base")

    UPLOAD_FOLDER = "temp"

    @staticmethod
    def speech_to_text(audio):

        os.makedirs(
            SpeechService.UPLOAD_FOLDER,
            exist_ok=True
        )

        # If FastAPI UploadFile
        if hasattr(audio, "filename"):

            file_path = os.path.join(
                SpeechService.UPLOAD_FOLDER,
                audio.filename
            )

            with open(file_path, "wb") as f:
                f.write(audio.file.read())

        else:
            # Already a file path
            file_path = audio

        result = SpeechService.model.transcribe(file_path)

        return result["text"]

    @staticmethod
    def evaluate_audio(
        audio,
        question: str
    ):

        transcript = SpeechService.speech_to_text(audio)

        ai_result = GeminiService.evaluate_answer(
            question=question,
            answer=transcript
        )

        return {
            "transcript": transcript,
            "evaluation": ai_result
        }