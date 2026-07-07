"""
Digital Shadow Engine
Base Embedding Provider
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from typing import List


class BaseEmbeddingProvider(ABC):
    """
    Interface for generating text embeddings.
    """

    @property
    @abstractmethod
    def model_name(self) -> str:
        """Name of the embedding model."""

    @property
    @abstractmethod
    def dimensions(self) -> int:
        """Number of dimensions in the output embedding."""

    @abstractmethod
    async def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for a single string.
        """

    @abstractmethod
    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a batch of strings.
        """