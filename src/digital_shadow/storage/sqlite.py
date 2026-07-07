"""
SQLite Storage Backend
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from digital_shadow.configs.logging import logger
from digital_shadow.storage.database import Database


class SQLiteDatabase(Database):

    def __init__(self, database_path: str) -> None:

        self.database_path = Path(database_path)
        self.connection: sqlite3.Connection | None = None

    async def connect(self) -> None:

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.connection = sqlite3.connect(
            self.database_path
        )

        self.connection.row_factory = sqlite3.Row

        logger.info(
            f"Connected to SQLite: {self.database_path}"
        )

    async def disconnect(self) -> None:

        if self.connection:
            self.connection.close()
            self.connection = None

            logger.info("SQLite connection closed.")

    async def execute(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> None:

        assert self.connection is not None

        cursor = self.connection.cursor()

        cursor.execute(query, parameters or ())

    async def fetch_one(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> dict[str, Any] | None:

        assert self.connection is not None

        cursor = self.connection.cursor()

        cursor.execute(query, parameters or ())

        row = cursor.fetchone()

        if row is None:
            return None

        return dict(row)

    async def fetch_all(
        self,
        query: str,
        parameters: tuple[Any, ...] | None = None,
    ) -> list[dict[str, Any]]:

        assert self.connection is not None

        cursor = self.connection.cursor()

        cursor.execute(query, parameters or ())

        rows = cursor.fetchall()

        return [dict(row) for row in rows]

    async def commit(self) -> None:

        assert self.connection is not None

        self.connection.commit()

    async def rollback(self) -> None:

        assert self.connection is not None

        self.connection.rollback()