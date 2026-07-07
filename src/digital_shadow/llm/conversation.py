"""
Digital Shadow Engine
Conversation
"""

from __future__ import annotations

from digital_shadow.llm.models import Message


class Conversation:
    """
    Maintains conversation history.
    """

    def __init__(self) -> None:
        self._messages: list[Message] = []

    def add(
        self,
        role: str,
        content: str,
    ) -> None:

        self._messages.append(
            Message(
                role=role,
                content=content,
            )
        )

    def messages(self) -> list[Message]:
        return self._messages.copy()

    def clear(self) -> None:
        self._messages.clear()

    @property
    def length(self) -> int:
        return len(self._messages)