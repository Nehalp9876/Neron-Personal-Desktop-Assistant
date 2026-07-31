"""User profile and preference management."""

from typing import Any

from backend.logger import logger
from backend.memory.sqlite_store import SQLiteStore


class UserProfile:
    """Manages user preferences and profile data."""

    def __init__(self):
        self.store = SQLiteStore()
        self._preferences: dict[str, Any] = {}

    async def load(self):
        """Load user preferences from storage."""
        await self.store.initialize()
        cursor = await self.store.conn.execute(
            "SELECT value FROM metadata WHERE key = 'user_profile'"
        )
        row = await cursor.fetchone()
        if row:
            import json
            self._preferences = json.loads(row[0])
        logger.info("User profile loaded")

    async def save(self):
        """Save user preferences to storage."""
        import json
        await self.store.conn.execute(
            "INSERT OR REPLACE INTO metadata (key, value) VALUES (?, ?)",
            ("user_profile", json.dumps(self._preferences)),
        )
        await self.store.conn.commit()

    async def get(self, key: str, default: Any = None) -> Any:
        """Get a preference value."""
        return self._preferences.get(key, default)

    async def set(self, key: str, value: Any):
        """Set a preference value."""
        self._preferences[key] = value
        await self.save()
