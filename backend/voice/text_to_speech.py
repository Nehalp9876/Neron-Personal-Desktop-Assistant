"""Text-to-speech conversion module."""

import edge_tts
from typing import AsyncGenerator

from backend.logger import logger


class TextToSpeech:
    """Converts text to speech audio."""

    def __init__(self, provider: str = "edge", voice: str = "en-US-JennyNeural"):
        self.provider = provider
        self.voice = voice

    async def synthesize(self, text: str) -> bytes:
        """Synthesize text to audio bytes."""
        try:
            if self.provider == "edge":
                communicate = edge_tts.Communicate(text, self.voice)
                audio_bytes = b""
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        audio_bytes += chunk["data"]
                return audio_bytes
            else:
                # Fallback to pyttsx3 for offline TTS
                import pyttsx3
                engine = pyttsx3.init()
                engine.save_to_file(text, "temp_output.wav")
                engine.runAndWait()
                with open("temp_output.wav", "rb") as f:
                    return f.read()
        except Exception as e:
            logger.error(f"TTS synthesis failed: {e}")
            raise

    async def synthesize_stream(self, text: str) -> AsyncGenerator[bytes, None]:
        """Stream synthesized audio."""
        try:
            communicate = edge_tts.Communicate(text, self.voice)
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    yield chunk["data"]
        except Exception as e:
            logger.error(f"TTS stream failed: {e}")
            raise
