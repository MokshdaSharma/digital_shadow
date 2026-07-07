"""
Digital Shadow Engine
Abstract Database Interface
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Database(ABC):
    """
    Base class for all database implementations.
    """

    @abstractmethod
    async def connect(self) -> None:
        """Open the database connection."""

    @abstractmethod
    async def disconnect(self) -> None:
        """Close the database connection."""

    @abstractmethod
    async def execute(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> None:
        """Execute a query."""

    @abstractmethod
    async def fetch_one(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> dict[str, Any] | None:
        """Return a single row."""

    @abstractmethod
    async def fetch_all(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> list[dict[str, Any]]:
        """Return multiple rows."""

    @abstractmethod
    async def commit(self) -> None:
        """Commit pending transactions."""

    @abstractmethod
    async def rollback(self) -> None:
        """Rollback pending transactions."""