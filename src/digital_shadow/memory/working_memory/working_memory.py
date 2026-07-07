"""
Digital Shadow Engine
Working Memory

Extremely fast, small capacity memory representing the current focus of attention.
"""

from __future__ import annotations

from typing import List

from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class WorkingMemory(BaseMemory):
    """
    Working Memory manages the current context and immediate tasks.
    It has a strict capacity limit (e.g., 7 +/- 2 items).
    """

    def __init__(self, capacity: int = 10) -> None:
        self.capacity = capacity
        self._items: List[MemoryRecord] = []

    async def store(self, memory: MemoryRecord) -> None:
        """
        Store a new memory in working memory.
        If capacity is reached, the oldest item is evicted.
        """
        if len(self._items) >= self.capacity:
            self._items.pop(0)  # Simple FIFO eviction for working memory

        self._items.append(memory)

    async def retrieve(self, query: str) -> list[MemoryRecord]:
        """
        Search working memory linearly.
        Since working memory is very small, a simple loop is extremely fast.
        """
        query_lower = query.lower()
        return [
            item for item in self._items
            if query_lower in item.content.lower()
        ]

    async def delete(self, memory_id: str) -> None:
        """
        Remove a specific memory by ID.
        """
        self._items = [item for item in self._items if item.id != memory_id]

    async def clear(self) -> None:
        """
        Clear all working memory.
        """
        self._items.clear()

    def get_all(self) -> list[MemoryRecord]:
        """
        Return the entire working context.
        """
        return self._items.copy()