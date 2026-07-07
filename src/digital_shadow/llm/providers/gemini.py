"""
Digital Shadow Engine
Gemini Provider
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
    import google.generativeai as genai
except ImportError:
    genai = None


class GeminiProvider(LLMProvider):
    """
    Google Gemini API Provider implementation.
    """

    def __init__(self, model_name: str = "gemini-1.5-pro") -> None:
        if genai is None:
            raise LLMProviderError("Google Generative AI SDK not installed. Please install 'google-generativeai'.")
            
        self._model_name = model_name
        self._provider_name = "gemini"
        self._model: Any = None
        self._initialized = False

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def provider_name(self) -> str:
        return self._provider_name

    async def initialize(self) -> None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise LLMProviderError("GEMINI_API_KEY environment variable not set.")
            
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(self.model_name)
        self._initialized = True
        logger.info(f"Gemini provider initialized with model {self.model_name}.")

    async def shutdown(self) -> None:
        self._model = None
        self._initialized = False
        logger.info("Gemini provider shutdown.")

    async def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        
        if not self._initialized:
            raise LLMProviderError("Provider not initialized.")

        try:
            model = self._model
            if system_prompt:
                # Re-instantiate with system_instruction if provided
                model = genai.GenerativeModel(
                    self.model_name,
                    system_instruction=system_prompt
                )
                
            response = await model.generate_content_async(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                    **kwargs
                )
            )
            
            # Note: Usage metadata might vary depending on genai library version
            usage = Usage()
            if hasattr(response, "usage_metadata"):
                usage.prompt_tokens = getattr(response.usage_metadata, "prompt_token_count", 0)
                usage.completion_tokens = getattr(response.usage_metadata, "candidates_token_count", 0)
                usage.total_tokens = getattr(response.usage_metadata, "total_token_count", 0)

            return LLMResponse(
                text=response.text,
                model=self.model_name,
                finish_reason="stop",
                usage=usage
            )
        except Exception as e:
            raise LLMProviderError(f"Gemini generate failed: {e}")

    async def generate_chat(
        self,
        messages: list[Message],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        **kwargs: Any,
    ) -> LLMResponse:
        
        if not self._initialized:
            raise LLMProviderError("Provider not initialized.")

        try:
            # Transform standard messages to Gemini history format
            history = []
            for msg in messages[:-1]:  # Exclude the very last message which will be sent
                role = "user" if msg.role == "user" else "model"
                history.append({"role": role, "parts": [msg.content]})

            chat = self._model.start_chat(history=history)
            
            last_message = messages[-1].content
            
            response = await chat.send_message_async(
                last_message,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                    **kwargs
                )
            )

            usage = Usage()
            if hasattr(response, "usage_metadata"):
                usage.prompt_tokens = getattr(response.usage_metadata, "prompt_token_count", 0)
                usage.completion_tokens = getattr(response.usage_metadata, "candidates_token_count", 0)
                usage.total_tokens = getattr(response.usage_metadata, "total_token_count", 0)

            return LLMResponse(
                text=response.text,
                model=self.model_name,
                finish_reason="stop",
                usage=usage
            )
        except Exception as e:
            raise LLMProviderError(f"Gemini chat generate failed: {e}")

    async def generate_embeddings(self, text: str) -> list[float]:
        if not self._initialized:
            raise LLMProviderError("Provider not initialized.")

        try:
            result = genai.embed_content(
                model="models/embedding-001",
                content=text,
                task_type="retrieval_document"
            )
            return result['embedding']
        except Exception as e:
            raise LLMProviderError(f"Gemini embedding generation failed: {e}")

    async def health_check(self) -> bool:
        if not self._initialized:
            return False
            
        try:
            # simple fast call to verify key
            genai.get_model("models/gemini-1.5-pro")
            return True
        except Exception:
            return False
