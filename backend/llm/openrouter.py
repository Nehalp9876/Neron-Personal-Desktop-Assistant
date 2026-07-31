"""OpenRouter LLM provider implementation."""

from openai import AsyncOpenAI
from typing import Any, AsyncGenerator

from backend.llm.base import BaseLLM
from backend.config import settings
from backend.logger import logger


class OpenRouterLLM(BaseLLM):
    """OpenRouter LLM provider."""

    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
        )
        self.model = "openai/gpt-4o-mini"
        logger.info("Initialized OpenRouter LLM provider")

    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate a response using OpenRouter."""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                **kwargs,
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            logger.error(f"OpenRouter generation failed: {e}")
            raise

    async def generate_stream(self, prompt: str, **kwargs) -> AsyncGenerator[str, None]:
        """Stream a response from OpenRouter."""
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
            logger.error(f"OpenRouter stream failed: {e}")
            raise

