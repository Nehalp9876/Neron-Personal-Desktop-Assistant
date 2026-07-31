"""Session management for user conversations."""

import uuid
from datetime import datetime, timezone
from typing import Any

from backend.logger import logger


class Session:
    """Represents a single user session."""

    def __init__(self, session_id: str | None = None):
        self.id = session_id or str(uuid.uuid4())
        self.created_at = datetime.now(timezone.utc)
        self.updated_at = self.created_at
        self.metadata: dict[str, Any] = {}
        self.history: list[dict[str, Any]] = []

    def add_entry(self, entry: dict[str, Any]):
        """Add a conversation entry to history."""
        entry["timestamp"] = datetime.now(timezone.utc).isoformat()
        self.history.append(entry)
        self.updated_at = datetime.now(timezone.utc)


class SessionManager:
    """Manages multiple user sessions."""

    def __init__(self):
        self._sessions: dict[str, Session] = {}

    def get_or_create(self, session_id: str | None = None) -> Session:
        """Get existing session or create a new one."""
        if session_id and session_id in self._sessions:
            return self._sessions[session_id]
        session = Session(session_id)
        self._sessions[session.id] = session
        logger.info(f"Created session: {session.id}")
        return session

    def get(self, session_id: str) -> Session | None:
        """Get a session by ID."""
        return self._sessions.get(session_id)

    def delete(self, session_id: str):
        """Delete a session."""
        self._sessions.pop(session_id, None)
        logger.info(f"Deleted session: {session_id}")

    def list_active(self) -> list[Session]:
        """List all active sessions."""
        return list(self._sessions.values())
