"""Embedding generation for vector search."""

from backend.config import settings
from backend.logger import logger

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SentenceTransformer = None
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    logger.warning("sentence-transformers not available - embedding features disabled")


class Embeddings:
    """Generates embeddings for text using sentence-transformers."""

    def __init__(self):
        self.model = None
        self._available = SENTENCE_TRANSFORMERS_AVAILABLE

    async def initialize(self):
        """Load the embedding model."""
        if not self._available:
            logger.warning("Embeddings unavailable (sentence-transformers not installed)")
            return
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
        logger.info(f"Embedding model loaded: {settings.EMBEDDING_MODEL}")

    async def generate(self, text: str) -> list[float]:
        """Generate embedding vector for text."""
        if not self.model:
            await self.initialize()
        if not self.model:
            return []
        embedding = self.model.encode(text).tolist()
        return embedding

    async def generate_batch(self, texts: list[str]) -> list[list[float]]:
        """Generate embeddings for multiple texts."""
        if not self.model:
            await self.initialize()
        if not self.model:
            return []
        embeddings = self.model.encode(texts).tolist()
        return embeddings
