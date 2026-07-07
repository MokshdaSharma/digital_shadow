"""
Digital Shadow Engine
Task Management

Represents units of work executed asynchronously by the scheduler.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from dataclasses import field
from datetime import datetime
from enum import Enum
from typing import Any
from typing import Callable
from typing import Coroutine
from uuid import uuid4

from digital_shadow.configs.logging import logger


class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(slots=True)
class Task:
    """
    Represents an asynchronous background task.
    """

    name: str

    coroutine_func: Callable[..., Coroutine[Any, Any, Any]]

    args: tuple[Any, ...] = field(default_factory=tuple)

    kwargs: dict[str, Any] = field(default_factory=dict)

    id: str = field(default_factory=lambda: str(uuid4()))

    status: TaskStatus = TaskStatus.PENDING

    result: Any | None = None

    error: Exception | None = None

    created_at: datetime = field(default_factory=datetime.utcnow)

    started_at: datetime | None = None

    completed_at: datetime | None = None

    async def execute(self) -> Any:
        """
        Execute the task coroutine.
        """
        self.status = TaskStatus.RUNNING
        self.started_at = datetime.utcnow()
        logger.debug(f"Starting task: {self.name} ({self.id})")

        try:
            self.result = await self.coroutine_func(*self.args, **self.kwargs)
            self.status = TaskStatus.COMPLETED
            logger.debug(f"Completed task: {self.name} ({self.id})")
        except Exception as e:
            self.error = e
            self.status = TaskStatus.FAILED
            logger.error(f"Task failed: {self.name} ({self.id}) - {e}")
            raise
        finally:
            self.completed_at = datetime.utcnow()

        return self.result