"""
Digital Shadow Engine
OpenAI Provider
"""

from __future__ import annotations

import os
from typing import Any

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import LLMProviderError
from digital_shadow.llm.base_llm import LLMProvider
from digital_shadow.llm.models.message import Message
from digital_shadow.llm.models.response import LLMResponse
from digital_shadow.llm.models.usage import Usage

try:
    from openai import AsyncOpenAI
except ImportError:
    AsyncOpenAI = None


class OpenAIProvider(LLMProvider):
    """
    OpenAI API Provider implementation.
    """

    def __init__(self, model_name: str = "gpt-4o") -> None:
        if AsyncOpenAI is None:
            raise LLMProviderError("OpenAI SDK not installed. Please install 'openai'.")
            
        self._model_name = model_name
        self._provider_name = "openai"
        self.client: AsyncOpenAI | None = None

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def provider_name(self) -> str:
        return self._provider_name

    async def initialize(self) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise LLMProviderError("OPENAI_API_KEY environment variable not set.")
            
        self.client = AsyncOpenAI(api_key=api_key)
        logger.info(f"OpenAI provider initialized with model {self.model_name}.")

    async def shutdown(self) -> None:
        if self.client:
            await self.client.close()
            self.client = None
        logger.info("OpenAI provider shutdown.")

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        
        if not self.client:
            raise LLMProviderError("Provider not initialized.")

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
            
        messages.append({"role": "user", "content": prompt})

        try:
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs
            )
            
            choice = response.choices[0]
            usage = response.usage
            
            return LLMResponse(
                text=choice.message.content or "",
                model=self.model_name,
                finish_reason=choice.finish_reason,
                usage=Usage(
                    prompt_tokens=usage.prompt_tokens if usage else 0,
                    completion_tokens=usage.completion_tokens if usage else 0,
                    total_tokens=usage.total_tokens if usage else 0
                )
            )
        except Exception as e:
            raise LLMProviderError(f"OpenAI generate failed: {e}")

    async def generate_chat(
        self,
        messages: list[Message],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        
        if not self.client:
            raise LLMProviderError("Provider not initialized.")

        formatted_messages = [msg.to_dict() for msg in messages]

        try:
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=formatted_messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs
            )
            
            choice = response.choices[0]
            usage = response.usage
            
            return LLMResponse(
                text=choice.message.content or "",
                model=self.model_name,
                finish_reason=choice.finish_reason,
                usage=Usage(
                    prompt_tokens=usage.prompt_tokens if usage else 0,
                    completion_tokens=usage.completion_tokens if usage else 0,
                    total_tokens=usage.total_tokens if usage else 0
                )
            )
        except Exception as e:
            raise LLMProviderError(f"OpenAI chat generate failed: {e}")

    async def generate_embeddings(self, text: str) -> list[float]:
        if not self.client:
            raise LLMProviderError("Provider not initialized.")

        try:
            response = await self.client.embeddings.create(
                model="text-embedding-3-small",
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            raise LLMProviderError(f"OpenAI embedding generation failed: {e}")

    async def health_check(self) -> bool:
        if not self.client:
            return False
            
        try:
            await self.client.models.list()
            return True
        except Exception:
            return False