"""
Digital Shadow Engine
Prompt Manager

Centralized prompt construction for all LLM providers.
"""

from __future__ import annotations

from digital_shadow.llm.models import Message


class PromptManager:
    """
    Builds prompts for LLM interactions.
    """

    def __init__(
        self,
        default_system_prompt: str = (
            "You are the Digital Shadow Engine, an intelligent AI "
            "assistant with persistent memory and reasoning abilities."
        ),
    ) -> None:
        self.default_system_prompt = default_system_prompt

    def build_prompt(
        self,
        user_prompt: str,
        system_prompt: str | None = None,
        context: str | None = None,
    ) -> list[Message]:
        """
        Build a conversation from a single prompt.
        """

        messages: list[Message] = []

        messages.append(
            Message(
                role="system",
                content=system_prompt or self.default_system_prompt,
            )
        )

        if context:
            messages.append(
                Message(
                    role="system",
                    content=f"Context:\n{context}",
                )
            )

        messages.append(
            Message(
                role="user",
                content=user_prompt,
            )
        )

        return messages

    def append_message(
        self,
        messages: list[Message],
        role: str,
        content: str,
    ) -> list[Message]:
        """
        Append a new message.
        """

        messages.append(
            Message(
                role=role,
                content=content,
            )
        )

        return messages

    def inject_context(
        self,
        messages: list[Message],
        context: str,
    ) -> list[Message]:
        """
        Insert retrieval context before the latest user message.
        """

        enriched = messages.copy()

        insert_at = 1 if enriched and enriched[0].role == "system" else 0

        enriched.insert(
            insert_at,
            Message(
                role="system",
                content=f"Relevant Context:\n{context}",
            ),
        )

        return enriched