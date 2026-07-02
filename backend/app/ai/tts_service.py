import os

from elevenlabs.client import ElevenLabs

from app.core.config import ELEVENLABS_API_KEY


client = ElevenLabs(
    api_key=ELEVENLABS_API_KEY
)

print("ElevenLabs Client Initialized with API Key:", ELEVENLABS_API_KEY)

class TTSService:

    AUDIO_FOLDER = "static/audio"

    @staticmethod
    def text_to_speech(text: str, filename: str):

        os.makedirs(
            TTSService.AUDIO_FOLDER,
            exist_ok=True
        )

        filepath = os.path.join(
            TTSService.AUDIO_FOLDER,
            filename
        )

        audio = client.text_to_speech.convert(
            voice_id="EXAVITQu4vr4xnSDxMaL",   # Bella (female)
            model_id="eleven_multilingual_v2",
            text=text
        )

        with open(filepath, "wb") as f:
            for chunk in audio:
                f.write(chunk)

        return filepath