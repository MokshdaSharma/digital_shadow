"""
Digital Shadow Engine
Task Scheduler

Schedules and executes asynchronous background tasks.
"""

from __future__ import annotations

import asyncio
from typing import Dict

from digital_shadow.configs.logging import logger
from digital_shadow.core.task import Task


class Scheduler:
    """
    Asynchronous task scheduler.
    """

    def __init__(self) -> None:
        self._tasks: Dict[str, Task] = {}
        self._running = False

    def register(self, task: Task) -> None:
        """
        Register a task with the scheduler.
        """

        if task.name in self._tasks:
            raise ValueError(
                f"Task '{task.name}' is already registered."
            )

        self._tasks[task.name] = task

        logger.info(f"Registered task: {task.name}")

    def unregister(self, task_name: str) -> None:
        """
        Remove a task.
        """

        self._tasks.pop(task_name, None)

    def get(self, task_name: str) -> Task:
        """
        Retrieve a task.
        """

        return self._tasks[task_name]

    def list_tasks(self) -> list[str]:
        """
        List all registered task names.
        """

        return list(self._tasks.keys())

    async def _run_task(self, task: Task) -> None:
        """
        Execute a single task safely.
        """

        try:
            await task.execute()

        except Exception as exc:
            logger.exception(
                f"Task '{task.name}' failed: {exc}"
            )

    async def run(self) -> None:
        """
        Start the scheduler loop.
        """

        self._running = True

        logger.info("Scheduler started.")

        while self._running:

            pending = []

            for task in self._tasks.values():

                if not task.enabled:
                    continue

                if task.ready:
                    pending.append(
                        asyncio.create_task(
                            self._run_task(task)
                        )
                    )

            if pending:
                await asyncio.gather(*pending)

            await asyncio.sleep(0.05)

        logger.info("Scheduler stopped.")

    async def stop(self) -> None:
        """
        Stop the scheduler.
        """

        self._running = False