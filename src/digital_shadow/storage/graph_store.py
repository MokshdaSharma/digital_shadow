"""
Digital Shadow Engine
Abstract Knowledge Graph Storage
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from typing import Any


class GraphStore(ABC):
    """
    Base interface for graph databases.
    """

    @abstractmethod
    async def connect(self) -> None:
        raise NotImplementedError

    @abstractmethod
    async def disconnect(self) -> None:
        raise NotImplementedError

    @abstractmethod
    async def add_node(
        self,
        node_id: str,
        labels: list[str],
        properties: dict[str, Any],
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def add_relationship(
        self,
        source: str,
        target: str,
        relationship: str,
        properties: dict[str, Any] | None = None,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def get_node(
        self,
        node_id: str,
    ) -> dict[str, Any] | None:
        raise NotImplementedError

    @abstractmethod
    async def find_path(
        self,
        source: str,
        target: str,
    ) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    async def delete_node(
        self,
        node_id: str,
    ) -> None:
        raise NotImplementedError