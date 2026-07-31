"""Audio utilities for processing and manipulation."""

import io
from typing import BinaryIO

import pydub
import numpy as np

from backend.logger import logger


class AudioUtils:
    """Utility class for audio processing operations."""

    @staticmethod
    def convert_to_wav(audio_bytes: bytes, sample_rate: int = 16000) -> bytes:
        """Convert raw audio bytes to WAV format."""
        try:
            audio = pydub.AudioSegment(
                data=audio_bytes,
                sample_width=2,
                frame_rate=sample_rate,
                channels=1,
            )
            buffer = io.BytesIO()
            audio.export(buffer, format="wav")
            return buffer.getvalue()
        except Exception as e:
            logger.error(f"Audio conversion failed: {e}")
            raise

    @staticmethod
    def normalize_volume(audio_bytes: bytes, target_dbfs: float = -20.0) -> bytes:
        """Normalize audio volume to target dBFS level."""
        audio = pydub.AudioSegment.from_file(io.BytesIO(audio_bytes))
        change_in_dbfs = target_dbfs - audio.dBFS
        normalized = audio.apply_gain(change_in_dbfs)
        buffer = io.BytesIO()
        normalized.export(buffer, format="wav")
        return buffer.getvalue()

    @staticmethod
    def remove_silence(audio_bytes: bytes, silence_thresh: int = -40, min_silence_len: int = 500) -> bytes:
        """Remove silence from audio."""
        audio = pydub.AudioSegment.from_file(io.BytesIO(audio_bytes))
        segments = pydub.silence.split_on_silence(
            audio,
            min_silence_len=min_silence_len,
            silence_thresh=silence_thresh,
        )
        if segments:
            combined = sum(segments)
            buffer = io.BytesIO()
            combined.export(buffer, format="wav")
            return buffer.getvalue()
        return audio_bytes
