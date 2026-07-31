"""Microphone input handling for audio capture."""

import asyncio
import queue
from typing import AsyncGenerator

import pyaudio

from backend.logger import logger


class Microphone:
    """Handles audio capture from the microphone."""

    def __init__(self, sample_rate: int = 16000, chunk_size: int = 1024):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self._is_recording = False

    async def start_recording(self) -> AsyncGenerator[bytes, None]:
        """Start recording audio and yield chunks."""
        self._is_recording = True
        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk_size,
        )
        logger.info("Microphone recording started")

        while self._is_recording:
            data = self.stream.read(self.chunk_size, exception_on_overflow=False)
            yield data
            await asyncio.sleep(0.01)

    def stop_recording(self):
        """Stop recording audio."""
        self._is_recording = False
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        logger.info("Microphone recording stopped")

    def __del__(self):
        self.audio.terminate()
