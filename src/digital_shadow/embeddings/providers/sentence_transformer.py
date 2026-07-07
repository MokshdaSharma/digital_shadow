"""
Digital Shadow Engine
Sentence Transformer Embedding Provider
"""

from __future__ import annotations

import asyncio
from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.embeddings.base_embedding import BaseEmbeddingProvider

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    SentenceTransformer = None


class SentenceTransformerProvider(BaseEmbeddingProvider):
    """
    Local embedding provider using sentence-transformers.
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2") -> None:
        if SentenceTransformer is None:
            raise RuntimeError("sentence-transformers not installed.")
            
        self._model_name = model_name
        self._model = SentenceTransformer(model_name)
        # Determine dimensions by doing a dummy run
        self._dimensions = len(self._model.encode("dummy"))
        logger.info(f"Initialized SentenceTransformer: {model_name} (dim: {self._dimensions})")

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dimensions(self) -> int:
        return self._dimensions

    async def embed_text(self, text: str) -> List[float]:
        # Run synchronous embedding in an executor to avoid blocking the event loop
        loop = asyncio.get_running_loop()
        embedding = await loop.run_in_executor(None, self._model.encode, text)
        return embedding.tolist()

    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        loop = asyncio.get_running_loop()
        embeddings = await loop.run_in_executor(None, self._model.encode, texts)
        return [emb.tolist() for emb in embeddings]