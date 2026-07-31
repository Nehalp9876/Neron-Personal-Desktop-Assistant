"""Wake word detection for hands-free activation."""

import asyncio
import re
from typing import Callable

from backend.config import settings
from backend.logger import logger


class WakeWordDetector:
    """Detects wake word in audio stream for activation."""

    def __init__(self):
        self.wake_word = settings.WAKE_WORD.lower()
        self._callback: Callable | None = None
        self._listening = False

    def on_wake_word(self, callback: Callable):
        """Register callback for wake word detection."""
        self._callback = callback

    async def start_listening(self, audio_stream):
        """Start listening for wake word in audio stream."""
        self._listening = True
        logger.info(f"Listening for wake word: '{self.wake_word}'")

        async for audio_chunk in audio_stream:
            if not self._listening:
                break

    def stop_listening(self):
        """Stop wake word detection."""
        self._listening = False

    def _detect(self, text: str) -> bool:
        """Check if text contains the wake word."""
        return bool(re.search(rf"\b{re.escape(self.wake_word)}\b", text.lower()))
