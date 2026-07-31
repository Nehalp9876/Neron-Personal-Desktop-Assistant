"""Speech-to-text conversion module."""

import io
from typing import AsyncGenerator

import speech_recognition as sr

from backend.logger import logger


class SpeechToText:
    """Converts audio speech to text using various backends."""

    def __init__(self, provider: str = "whisper"):
        self.provider = provider
        self.recognizer = sr.Recognizer()

    async def transcribe(self, audio_data: bytes) -> str:
        """Transcribe audio bytes to text."""
        try:
            audio = sr.AudioData(audio_data, sample_rate=16000, sample_width=2)
            if self.provider == "whisper":
                text = self.recognizer.recognize_whisper(audio, language="en")
            else:
                text = self.recognizer.recognize_google(audio)
            logger.info(f"Transcribed: {text[:50]}...")
            return text
        except sr.UnknownValueError:
            logger.warning("Could not understand audio")
            return ""
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            raise

    async def transcribe_stream(self, audio_stream: AsyncGenerator[bytes, None]) -> AsyncGenerator[str, None]:
        """Stream transcription from an audio stream."""
        async for chunk in audio_stream:
            text = await self.transcribe(chunk)
            if text:
                yield text
