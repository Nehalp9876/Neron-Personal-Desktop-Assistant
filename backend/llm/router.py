"""LLM provider router that selects the appropriate backend."""

from typing import Any, AsyncGenerator

from backend.config import settings
from backend.logger import logger
from backend.llm.base import BaseLLM
from backend.llm.gemini import GeminiLLM
from backend.llm.openrouter import OpenRouterLLM
from backend.llm.groq import GroqLLM
from backend.llm.ollama import OllamaLLM


class LLMRouter:
    """Routes LLM requests to the configured provider."""

    def __init__(self):
        self._providers: dict[str, BaseLLM] = {}
        self._default_provider = settings.DEFAULT_LLM_PROVIDER
        self._initialize_providers()

    def _initialize_providers(self):
        """Initialize available LLM providers."""
        if settings.GEMINI_API_KEY:
            self._providers["gemini"] = GeminiLLM()
        if settings.OPENROUTER_API_KEY:
            self._providers["openrouter"] = OpenRouterLLM()
        if settings.GROQ_API_KEY:
            self._providers["groq"] = GroqLLM()
        if settings.OLLAMA_BASE_URL:
            self._providers["ollama"] = OllamaLLM()
        logger.info(f"LLM providers loaded: {list(self._providers.keys())}")

    def get_provider(self, name: str | None = None) -> BaseLLM:
        """Get the specified or default LLM provider."""
        if not self._providers:
            raise RuntimeError("No LLM providers configured. Set an API key or OLLAMA_BASE_URL.")
        provider_name = name or self._default_provider
        provider = self._providers.get(provider_name)
        if not provider:
            # Fallback to first available
            provider = next(iter(self._providers.values()))
            logger.warning(f"Provider '{provider_name}' not found, using fallback")
        return provider

    async def generate(self, prompt: str, provider: str | None = None, **kwargs) -> str:
        """Generate a response using the selected provider."""
        llm = self.get_provider(provider)
        return await llm.generate(prompt, **kwargs)

    async def generate_stream(self, prompt: str, provider: str | None = None, **kwargs) -> AsyncGenerator[str, None]:
        """Stream a response using the selected provider."""
        llm = self.get_provider(provider)
        async for chunk in llm.generate_stream(prompt, **kwargs):
            yield chunk
