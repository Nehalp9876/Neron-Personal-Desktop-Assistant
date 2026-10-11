"""Vector store for semantic search using ChromaDB."""

from typing import Any

from backend.config import settings
from backend.logger import logger

try:
    import chromadb
    from chromadb.config import Settings
    CHROMADB_AVAILABLE = True
except ImportError:
    chromadb = None
    Settings = None
    CHROMADB_AVAILABLE = False
    logger.warning("chromadb not available - vector memory disabled")


class VectorStore:
    """Vector database for semantic memory search."""

    def __init__(self):
        self.client = None
        self.collection = None
        self._available = CHROMADB_AVAILABLE

    async def initialize(self):
        """Initialize ChromaDB client and collection."""
        if not self._available:
            logger.warning("Vector store unavailable (chromadb not installed)")
            return
        self.client = chromadb.PersistentClient(
            path=settings.VECTOR_STORE_PATH,
            settings=Settings(anonymized_telemetry=False),
        )
        self.collection = self.client.get_or_create_collection(
            name="neron_memory",
            metadata={"hnsw:space": "cosine"},
        )
        logger.info(f"Vector store initialized at {settings.VECTOR_STORE_PATH}")

    async def shutdown(self):
        """Clean up vector store resources."""
        logger.info("Vector store shut down")

    async def store(self, session_id: str, text: str, embedding: list[float]):
        """Store a text entry with its embedding."""
        if not self.collection:
            return
        self.collection.add(
            embeddings=[embedding],
            documents=[text],
            metadatas=[{"session_id": session_id}],
            ids=[f"{session_id}_{hash(text)}"],
        )

    async def search(self, query_embedding: list[float], limit: int = 5) -> list[dict[str, Any]]:
        """Search for similar entries."""
        if not self.collection:
            return []
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=limit,
        )
        return [
            {"text": doc, "metadata": meta, "distance": dist}
            for doc, meta, dist in zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0],
            )
        ]
