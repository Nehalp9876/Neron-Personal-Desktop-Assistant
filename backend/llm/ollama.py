"""Ollama local LLM provider implementation."""

import json
import httpx
from typing import AsyncGenerator

from backend.llm.base import BaseLLM
from backend.config import settings
from backend.logger import logger


class OllamaLLM(BaseLLM):
    """Ollama local LLM provider."""

    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL.rstrip("/").removesuffix("/v1")
        self.model = settings.OLLAMA_MODEL
        logger.info(f"Initialized Ollama LLM provider (model={self.model}, base_url={self.base_url})")

    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate a response using Ollama."""
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json={
                        "model": self.model,
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": False,
                        **kwargs,
                    },
                )
                response.raise_for_status()
                data = response.json()
                return data.get("message", {}).get("content", "")
        except Exception as e:
            logger.error(f"Ollama generation failed: {e}")
            raise

    async def generate_stream(self, prompt: str, **kwargs) -> AsyncGenerator[str, None]:
        """Stream a response from Ollama."""
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                async with client.stream(
                    "POST",
                    f"{self.base_url}/api/chat",
                    json={
                        "model": self.model,
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": True,
                        **kwargs,
                    },
                ) as response:
                    response.raise_for_status()
                    async for line in response.aiter_lines():
                        if not line:
                            continue
                        data = json.loads(line)
                        content = data.get("message", {}).get("content", "")
                        if content:
                            yield content
        except Exception as e:
            logger.error(f"Ollama stream failed: {e}")
            raise
