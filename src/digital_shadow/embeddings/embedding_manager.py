"""
Digital Shadow Engine
Embedding Manager

Central embedding service used throughout the engine.
"""

from __future__ import annotations

from digital_shadow.core.base_component import BaseComponent
from digital_shadow.embeddings.base_embedding import EmbeddingProvider


class EmbeddingManager(BaseComponent):

    component_name = "EmbeddingManager"

    def __init__(
        self,
        provider: EmbeddingProvider,
    ) -> None:

        super().__init__()

        self.provider = provider

    async def initialize(self) -> None:
        await self.provider.initialize()

    async def shutdown(self) -> None:
        await self.provider.shutdown()

    async def embed(
        self,
        text: str,
    ) -> list[float]:

        return await self.provider.embed_text(text)

    async def embed_many(
        self,
        texts: list[str],
    ) -> list[list[float]]:

        return await self.provider.embed_batch(texts)

    @property
    def dimension(self) -> int:
        return self.provider.dimension

    @property
    def provider_name(self) -> str:
        return self.provider.model_name