"""
Digital Shadow Engine
Base LLM Provider
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from typing import Any

from digital_shadow.llm.models import LLMResponse
from digital_shadow.llm.models import Message


class LLMProvider(ABC):
    """
    Abstract interface implemented by all LLM providers.

    Every provider (OpenAI, Gemini, Ollama, Hugging Face, etc.)
    must implement this interface so the rest of the engine
    remains provider-independent.
    """

    @property
    @abstractmethod
    def model_name(self) -> str:
        """
        Return the underlying model name.
        """

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """
        Return the provider name.
        Example:
            openai
            gemini
            ollama
        """

    @abstractmethod
    async def initialize(self) -> None:
        """
        Initialize the provider.
        """

    @abstractmethod
    async def shutdown(self) -> None:
        """
        Release resources.
        """

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        """
        Generate text from a prompt.
        """

    @abstractmethod
    async def generate_chat(
        self,
        messages: list[Message],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        """
        Generate text from a conversation.
        """

    @abstractmethod
    async def generate_embeddings(
        self,
        text: str,
    ) -> list[float]:
        """
        Optional embedding endpoint.

        Providers that do not support embeddings should
        raise NotImplementedError.
        """
        raise NotImplementedError

    @abstractmethod
    async def health_check(self) -> bool:
        """
        Check whether the provider is available.
        """