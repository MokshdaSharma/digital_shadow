"""
Digital Shadow Engine
Conversation History
"""

from __future__ import annotations

from collections import deque

from digital_shadow.llm.conversation import Conversation


class ConversationHistory:
    """
    Stores multiple conversations.
    """

    def __init__(
        self,
        max_conversations: int = 100,
    ) -> None:

        self._history: deque[Conversation] = deque(
            maxlen=max_conversations
        )

    def add(
        self,
        conversation: Conversation,
    ) -> None:

        self._history.append(conversation)

    def latest(self) -> Conversation | None:

        if not self._history:
            return None

        return self._history[-1]

    def all(self) -> list[Conversation]:
        return list(self._history)

    def clear(self) -> None:
        self._history.clear()