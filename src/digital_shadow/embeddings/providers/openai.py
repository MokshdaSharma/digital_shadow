"""
Digital Shadow Engine
OpenAI Embedding Provider
"""

from __future__ import annotations

from openai import AsyncOpenAI

from digital_shadow.embeddings.base_embedding import EmbeddingProvider
from digital_shadow.embeddings.embedding_factory import EmbeddingFactory


class OpenAIEmbeddingProvider(EmbeddingProvider):
    """
    OpenAI embedding provider.
    """

    def __init__(
        self,
        api_key: str,
        model_name: str = "text-embedding-3-small",
    ) -> None:

        self._model_name = model_name
        self._client = AsyncOpenAI(api_key=api_key)

        self._dimension = 1536

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dimension(self) -> int:
        return self._dimension

    async def initialize(self) -> None:
        """
        Nothing to initialize.
        """

    async def shutdown(self) -> None:
        """
        Nothing to clean up.
        """

    async def embed_text(
        self,
        text: str,
    ) -> list[float]:

        response = await self._client.embeddings.create(
            model=self._model_name,
            input=text,
        )

        return response.data[0].embedding

    async def embed_batch(
        self,
        texts: list[str],
    ) -> list[list[float]]:

        response = await self._client.embeddings.create(
            model=self._model_name,
            input=texts,
        )

        return [
            item.embedding
            for item in response.data
        ]


EmbeddingFactory.register(
    "openai",
    OpenAIEmbeddingProvider,
)