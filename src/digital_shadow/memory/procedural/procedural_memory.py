"""
Digital Shadow Engine
Procedural Memory

Stores workflows, scripts, and learned skills.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import List

from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class ProceduralMemory(BaseMemory):
    """
    Procedural Memory: How to do things.
    Stores executable patterns, code snippets, and standard operating procedures.
    """

    def __init__(self) -> None:
        self._skills: Dict[str, MemoryRecord] = {}

    async def store(self, memory: MemoryRecord) -> None:
        """
        Learn a new skill/procedure.
        """
        # We expect the 'metadata' to contain structured steps or executable code
        self._skills[memory.id] = memory

    async def retrieve(self, query: str) -> list[MemoryRecord]:
        """
        Find a relevant skill based on the query.
        """
        query_lower = query.lower()
        return [
            skill for skill in self._skills.values()
            if query_lower in skill.content.lower()
        ]

    async def get_skill_by_name(self, name: str) -> MemoryRecord | None:
        """
        Retrieve a specific skill explicitly by its named metadata property.
        """
        for skill in self._skills.values():
            if skill.metadata.get("skill_name") == name:
                return skill
        return None

    async def delete(self, memory_id: str) -> None:
        """
        Forget a skill.
        """
        self._skills.pop(memory_id, None)

    async def clear(self) -> None:
        """
        Wipe all skills.
        """
        self._skills.clear()