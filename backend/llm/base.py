"""Base LLM provider interface."""

from abc import ABC, abstractmethod
from typing import Any


class BaseLLM(ABC):
    """Abstract base class for LLM providers."""

    @abstractmethod
    async def generate(self, prompt: str, **kwargs) -> str:
        """Generate a response from the LLM."""
        pass

    @abstractmethod
    async def generate_stream(self, prompt: str, **kwargs) -> Any:
        """Stream a response from the LLM."""
        pass

