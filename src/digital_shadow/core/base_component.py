"""
Base class for every Digital Shadow subsystem.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from digital_shadow.configs.logging import logger


class BaseComponent(ABC):
    """
    Every subsystem inherits from BaseComponent.

    Examples
    --------
    MemoryEngine
    KnowledgeGraph
    PersonalityEngine
    PredictionEngine
    VisionEngine
    AudioEngine
    """

    component_name: str = "UnnamedComponent"

    def __init__(self) -> None:
        self.initialized = False

    @abstractmethod
    async def initialize(self) -> None:
        """
        Initialize resources.
        """

    @abstractmethod
    async def shutdown(self) -> None:
        """
        Release resources.
        """

    async def start(self) -> None:
        logger.info(f"[{self.component_name}] Initializing...")

        await self.initialize()

        self.initialized = True

        logger.success(f"[{self.component_name}] Ready.")

    async def stop(self) -> None:
        logger.info(f"[{self.component_name}] Shutting down...")

        await self.shutdown()

        self.initialized = False

        logger.success(f"[{self.component_name}] Offline.")