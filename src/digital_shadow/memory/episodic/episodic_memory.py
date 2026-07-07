"""
Digital Shadow Engine
Episodic Memory

Stores time-based experiences and events.
"""

from __future__ import annotations

from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class EpisodicMemory(BaseMemory):
    """
    Episodic Memory

    Example:

    "Met Alice during the AI conference."

    "Worked on Digital Shadow Engine on July 7."
    """

    def __init__(self) -> None:
        self._events: list[MemoryRecord] = []

    async def store(self, memory: MemoryRecord) -> None:
        self._events.append(memory)

    async def retrieve(
        self,
        query: str,
    ) -> list[MemoryRecord]:

        query = query.lower()

        return [
            event
            for event in self._events
            if query in event.content.lower()
        ]

    async def delete(
        self,
        memory_id: str,
    ) -> None:

        self._events = [
            event
            for event in self._events
            if event.id != memory_id
        ]

    async def clear(self) -> None:
        self._events.clear()

    def latest(self, limit: int = 10) -> list[MemoryRecord]:
        return self._events[-limit:]