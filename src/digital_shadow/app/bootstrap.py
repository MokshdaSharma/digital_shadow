"""
Digital Shadow Engine
Application Bootstrap

Initializes the engine and registers all core services.
"""

from __future__ import annotations

from configs.logging import logger
from core.registry import Registry
from core.event_bus import EventBus
from core.orchestrator import Orchestrator


class Bootstrap:
    """
    Initializes every core service exactly once.
    """

    def __init__(self) -> None:
        self.registry = Registry()
        self.event_bus = EventBus()

    def initialize(self) -> Orchestrator:
        logger.info("Bootstrapping Digital Shadow Engine...")

        orchestrator = Orchestrator(
            registry=self.registry,
            event_bus=self.event_bus,
        )

        self.registry.register("event_bus", self.event_bus)
        self.registry.register("orchestrator", orchestrator)

        logger.success("Bootstrap complete.")

        return orchestrator