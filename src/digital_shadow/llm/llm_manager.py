"""
Digital Shadow Engine
LLM Manager
"""

from __future__ import annotations

from typing import Any

from digital_shadow.core.base_component import BaseComponent
from digital_shadow.llm.base_llm import LLMProvider


class LLMManager(BaseComponent):
    """
    Central interface for language model interactions.
    """

    component_name = "LLMManager"

    def __init__(
        self,
        provider: LLMProvider,
    ) -> None:

        super().__init__()

        self.provider = provider

    async def initialize(self) -> None:
        await self.provider.initialize()

    async def shutdown(self) -> None:
        await self.provider.shutdown()

    async def complete(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> str:

        return await self.provider.generate(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs,
        )

    async def chat(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> str:

        return await self.provider.generate_chat(
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs,
        )

    @property
    def model_name(self) -> str:
        return self.provider.model_name