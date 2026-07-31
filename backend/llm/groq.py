"""Groq LLM provider implementation."""

from groq import AsyncGroq
from typing import Any, AsyncGenerator

from backend.llm.base import BaseLLM
from backend.config import settings
from backend.logger import logger


class GroqLLM(BaseLLM):
    """Groq LLM provider."""

    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY)
        self.model = "llama-3.1-70b-versatile"
        logger.info("Initialized Groq LLM provider")

    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate a response using Groq."""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                **kwargs,
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            logger.error(f"Groq generation failed: {e}")
            raise

    async def generate_stream(self, prompt: str, **kwargs) -> AsyncGenerator[str, None]:
        """Stream a response from Groq."""
        try:
            stream = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                stream=True,
                **kwargs,
            )
            async for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
        except Exception as e:
            logger.error(f"Groq stream failed: {e}")
            raise
