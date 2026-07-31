"""Context management for building rich conversation context."""

from typing import Any

from backend.core.session import Session
from backend.logger import logger


class ContextManager:
    """Builds and manages context for LLM interactions."""

    def __init__(self, max_history: int = 50):
        self.max_history = max_history

    def build_context(self, session: Session, current_task: str) -> dict[str, Any]:
        """Build context from session history and current task."""
        recent_history = session.history[-self.max_history:] if session.history else []

        context = {
            "session_id": session.id,
            "current_task": current_task,
            "history": recent_history,
            "metadata": session.metadata,
        }
        return context

    def update_context(self, session: Session, key: str, value: Any):
        """Update session metadata."""
        session.metadata[key] = value
        logger.debug(f"Context updated: {key}={value}")
