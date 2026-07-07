"""
Digital Shadow Engine
Semantic Memory

Stores facts, concepts, entities, and relationships that are
independent of a specific event or time.
"""

from __future__ import annotations

from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class SemanticMemory(BaseMemory):
    """
    Semantic Memory

    Example:
        "Paris is the capital of France."

        "John's favorite programming language is Python."

        "TensorFlow is a machine learning framework."
    """

    def __init__(self) -> None:
        self._knowledge: dict[str, MemoryRecord] = {}

    async def store(self, memory: MemoryRecord) -> None:
        """
        Store or update factual knowledge.
        """

        self._knowledge[memory.id] = memory

    async def retrieve(self, query: str) -> list[MemoryRecord]:
        """
        Search factual knowledge.
        """

        query = query.lower()

        return [
            fact
            for fact in self._knowledge.values()
            if query in fact.content.lower()
        ]

    async def delete(self, memory_id: str) -> None:
        self._knowledge.pop(memory_id, None)

    async def clear(self) -> None:
        self._knowledge.clear()

    def count(self) -> int:
        return len(self._knowledge)