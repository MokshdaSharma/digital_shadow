"""
Digital Shadow Engine
LLM Factory
"""

from __future__ import annotations

from digital_shadow.llm.base_llm import LLMProvider


class LLMFactory:
    """
    Factory responsible for creating LLM providers.
    """

    _providers: dict[str, type[LLMProvider]] = {}

    @classmethod
    def register(
        cls,
        name: str,
        provider: type[LLMProvider],
    ) -> None:

        cls._providers[name.lower()] = provider

    @classmethod
    def create(
        cls,
        provider_name: str,
        **kwargs,
    ) -> LLMProvider:

        provider_name = provider_name.lower()

        if provider_name not in cls._providers:
            raise ValueError(
                f"Unknown LLM provider: {provider_name}"
            )

        return cls._providers[provider_name](**kwargs)

    @classmethod
    def available(cls) -> list[str]:
        return sorted(cls._providers.keys())