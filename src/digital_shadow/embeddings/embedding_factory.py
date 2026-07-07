"""
Digital Shadow Engine
Embedding Factory
"""

from __future__ import annotations

from digital_shadow.embeddings.base_embedding import EmbeddingProvider


class EmbeddingFactory:
    """
    Creates embedding providers.
    """

    _providers: dict[str, type[EmbeddingProvider]] = {}

    @classmethod
    def register(
        cls,
        name: str,
        provider: type[EmbeddingProvider],
    ) -> None:
        cls._providers[name.lower()] = provider

    @classmethod
    def create(
        cls,
        provider_name: str,
        **kwargs,
    ) -> EmbeddingProvider:

        provider_name = provider_name.lower()

        if provider_name not in cls._providers:
            raise ValueError(
                f"Unknown embedding provider: {provider_name}"
            )

        return cls._providers[provider_name](**kwargs)

    @classmethod
    def available(cls) -> list[str]:
        return sorted(cls._providers.keys())