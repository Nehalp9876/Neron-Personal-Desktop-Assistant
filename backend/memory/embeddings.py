"""Embedding generation for vector search."""

from sentence_transformers import SentenceTransformer

from backend.config import settings
from backend.logger import logger


class Embeddings:
    """Generates embeddings for text using sentence-transformers."""

    def __init__(self):
        self.model = None

    async def initialize(self):
        """Load the embedding model."""
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        logger.info(f"Embedding model loaded: {settings.EMBEDDING_MODEL}")

    async def generate(self, text: str) -> list[float]:
        """Generate embedding vector for text."""
        if not self.model:
            await self.initialize()
        embedding = self.model.encode(text).tolist()
        return embedding

    async def generate_batch(self, texts: list[str]) -> list[list[float]]:
        """Generate embeddings for multiple texts."""
        if not self.model:
            await self.initialize()
        embeddings = self.model.encode(texts).tolist()
        return embeddings
