"""SQLite-based persistent storage for conversations and metadata."""

import sqlite3
import json
import aiosqlite
from pathlib import Path
from typing import Any

from backend.config import settings
from backend.logger import logger


class SQLiteStore:
    """SQLite storage backend for conversations."""

    def __init__(self):
        db_path = Path(settings.BASE_DIR) / "database" / "neron.db" if hasattr(settings, 'BASE_DIR') else Path("backend/database/neron.db")
        self.db_path = str(db_path)
        self.conn: aiosqlite.Connection | None = None

    async def initialize(self):
        """Initialize database and create tables."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = await aiosqlite.connect(self.db_path)
        await self.conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                task TEXT NOT NULL,
                results TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await self.conn.execute("""
            CREATE TABLE IF NOT EXISTS metadata (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        await self.conn.commit()
        logger.info(f"SQLite store initialized at {self.db_path}")

    async def shutdown(self):
        """Close database connection."""
        if self.conn:
            await self.conn.close()

    async def store_conversation(self, session_id: str, task: str, results: list[dict]):
        """Store a conversation entry."""
        await self.conn.execute(
            "INSERT INTO conversations (session_id, task, results) VALUES (?, ?, ?)",
            (session_id, task, json.dumps(results)),
        )
        await self.conn.commit()

    async def get_conversations(self, session_id: str, limit: int = 50) -> list[dict]:
        """Get recent conversations for a session."""
        cursor = await self.conn.execute(
            "SELECT * FROM conversations WHERE session_id = ? ORDER BY created_at DESC LIMIT ?",
            (session_id, limit),
        )
        rows = await cursor.fetchall()
        return [
            {"id": row[0], "session_id": row[1], "task": row[2], "results": json.loads(row[3]), "created_at": row[4]}
            for row in rows
        ]
