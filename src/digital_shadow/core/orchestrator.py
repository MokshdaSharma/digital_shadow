"""
Main Engine Orchestrator.

Coordinates all engine modules and controls lifecycle.
"""

from __future__ import annotations

import asyncio

from configs.logging import logger
from core.event_bus import EventBus
from core.registry import Registry


class Orchestrator:

    def __init__(
        self,
        registry: Registry,
        event_bus: EventBus,
    ) -> None:

        self.registry = registry
        self.event_bus = event_bus

        self.running = False

    async def startup(self) -> None:

        logger.info("Starting Digital Shadow Engine...")

        self.running = True

        await self.event_bus.publish("engine.startup")

        logger.success("Engine started.")

    async def shutdown(self) -> None:

        logger.info("Stopping engine...")

        await self.event_bus.publish("engine.shutdown")

        self.running = False

        logger.success("Engine stopped.")

    async def update(self) -> None:

        while self.running:

            await self.event_bus.publish(
                "engine.tick"
            )

            await asyncio.sleep(0)

    async def run(self) -> None:

        await self.startup()

        try:
            await self.update()

        except KeyboardInterrupt:
            logger.warning("Shutdown requested.")

        finally:
            await self.shutdown()