"""
Digital Shadow Engine
PostgreSQL Database Manager
"""

from __future__ import annotations

import contextlib
from typing import AsyncGenerator
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import declarative_base

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import DigitalShadowError


Base = declarative_base()


class PostgresDatabaseError(DigitalShadowError):
    pass


class PostgresDatabaseManager:
    """
    Manages async connections to PostgreSQL.
    """

    def __init__(self, connection_string: str) -> None:
        self.connection_string = connection_string
        self._engine: Optional[AsyncEngine] = None
        self._sessionmaker: Optional[async_sessionmaker[AsyncSession]] = None

    async def connect(self) -> None:
        """
        Create the engine and sessionmaker.
        """
        if self._engine is not None:
            return

        try:
            self._engine = create_async_engine(
                self.connection_string,
                pool_pre_ping=True,
                echo=False,
            )
            self._sessionmaker = async_sessionmaker(
                bind=self._engine,
                expire_on_commit=False,
                class_=AsyncSession,
            )
            logger.info("Connected to PostgreSQL database.")
        except Exception as e:
            raise PostgresDatabaseError(f"Failed to connect to PostgreSQL: {e}")

    async def disconnect(self) -> None:
        """
        Dispose the engine.
        """
        if self._engine is None:
            return

        await self._engine.dispose()
        self._engine = None
        self._sessionmaker = None
        logger.info("Disconnected from PostgreSQL database.")

    async def create_all(self) -> None:
        """
        Create all tables defined in Base.metadata.
        """
        if self._engine is None:
            raise PostgresDatabaseError("Database not connected.")

        async with self._engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
            logger.info("Created all database tables.")

    @contextlib.asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """
        Provide a transactional scope around a series of operations.
        """
        if self._sessionmaker is None:
            raise PostgresDatabaseError("Database not connected.")

        session = self._sessionmaker()
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            logger.error(f"Transaction rollback due to error: {e}")
            raise
        finally:
            await session.close()
