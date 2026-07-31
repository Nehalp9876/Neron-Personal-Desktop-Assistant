"""Google Gemini LLM provider implementation."""

import google.generativeai as genai
from typing import Any, AsyncGenerator

from backend.llm.base import BaseLLM
from backend.config import settings
from backend.logger import logger


class GeminiLLM(BaseLLM):
    """Gemini LLM provider."""

    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-pro")
        logger.info("Initialized Gemini LLM provider")

    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate a response using Gemini."""
        try:
            response = await self.model.generate_content_async(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Gemini generation failed: {e}")
            raise

    async def generate_stream(self, prompt: str, **kwargs) -> AsyncGenerator[str, None]:
        """Stream a response from Gemini."""
        try:
            response = await self.model.generate_content_async(prompt, stream=True)
            async for chunk in response:
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            logger.error(f"Gemini stream failed: {e}")
            raise

