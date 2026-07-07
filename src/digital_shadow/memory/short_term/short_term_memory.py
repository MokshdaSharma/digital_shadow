"""
Digital Shadow Engine
Short-Term Memory

Acts as a buffer before consolidation into long-term or semantic memory.
"""

from __future__ import annotations

from datetime import datetime
from datetime import timedelta
from typing import Dict
from typing import List

from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class ShortTermMemory(BaseMemory):
    """
    Short-Term Memory stores recent interactions.
    Records decay over time unless consolidated.
    """

    def __init__(self, ttl_minutes: int = 60) -> None:
        self.ttl = timedelta(minutes=ttl_minutes)
        self._items: Dict[str, MemoryRecord] = {}

    async def store(self, memory: MemoryRecord) -> None:
        """
        Store memory in short term storage.
        """
        self._items[memory.id] = memory

    async def retrieve(self, query: str) -> list[MemoryRecord]:
        """
        Search valid (non-expired) short-term memories.
        """
        await self._evict_expired()
        
        query_lower = query.lower()
        return [
            item for item in self._items.values()
            if query_lower in item.content.lower()
        ]

    async def delete(self, memory_id: str) -> None:
        """
        Delete a specific short-term memory.
        """
        self._items.pop(memory_id, None)

    async def clear(self) -> None:
        """
        Clear all short-term memory.
        """
        self._items.clear()

    async def _evict_expired(self) -> None:
        """
        Internal method to remove items that have outlived their TTL.
        """
        now = datetime.utcnow()
        expired_ids = [
            memory_id for memory_id, item in self._items.items()
            if (now - item.updated_at) > self.ttl
        ]
        for memory_id in expired_ids:
            self._items.pop(memory_id)

    async def get_all_valid(self) -> list[MemoryRecord]:
        """
        Get all non-expired memories for consolidation routines.
        """
        await self._evict_expired()
        return list(self._items.values())