"""Memory manager coordinating SQLite and vector stores."""

from typing import Any

from backend.memory.sqlite_store import SQLiteStore
from backend.memory.vector_store import VectorStore
from backend.memory.embeddings import Embeddings
from backend.memory.profile import UserProfile
from backend.logger import logger


class MemoryManager:
    """Coordinates all memory systems for persistent context."""

    def __init__(self):
        self.sqlite = SQLiteStore()
        self.vector_store = VectorStore()
        self.embeddings = Embeddings()
        self.profile = UserProfile()

    async def initialize(self):
        """Initialize all memory backends."""
        await self.sqlite.initialize()
        await self.vector_store.initialize()
        logger.info("Memory systems initialized")

    async def shutdown(self):
        """Shutdown all memory backends."""
        await self.sqlite.shutdown()
        await self.vector_store.shutdown()
        logger.info("Memory systems shut down")

    async def store_conversation(self, session_id: str, task: str, results: list[dict]):
        """Store a conversation in memory."""
        # Store in SQLite
        await self.sqlite.store_conversation(session_id, task, results)

        # Generate embedding and store in vector DB
        text = f"Task: {task}\nResults: {results}"
        embedding = await self.embeddings.generate(text)
        await self.vector_store.store(session_id, text, embedding)

    async def search_similar(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        """Search for similar past conversations."""
        query_embedding = await self.embeddings.generate(query)
        return await self.vector_store.search(query_embedding, limit)
