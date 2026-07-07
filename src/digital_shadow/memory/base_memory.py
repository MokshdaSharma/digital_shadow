"""
Base Memory Interface
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from digital_shadow.memory.models.memory_record import MemoryRecord


class BaseMemory(ABC):

    @abstractmethod
    async def store(self, memory: MemoryRecord) -> None:
        raise NotImplementedError

    @abstractmethod
    async def retrieve(self, query: str):
        raise NotImplementedError

    @abstractmethod
    async def delete(self, memory_id: str) -> None:
        raise NotImplementedError

    @abstractmethod
    async def clear(self) -> None:
        raise NotImplementedError