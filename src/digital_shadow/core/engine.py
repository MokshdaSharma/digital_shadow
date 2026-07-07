"""
Central Engine Manager.

Responsible for managing every subsystem.
"""

from __future__ import annotations

from typing import Dict

from digital_shadow.configs.logging import logger
from digital_shadow.core.base_component import BaseComponent


class Engine:
    """
    Central engine controller.
    """

    def __init__(self) -> None:

        self.components: Dict[str, BaseComponent] = {}

    def register(
        self,
        component: BaseComponent,
    ) -> None:

        name = component.component_name

        if name in self.components:
            raise ValueError(
                f"Component '{name}' already exists."
            )

        self.components[name] = component

        logger.info(f"Registered component: {name}")

    async def initialize(self) -> None:

        logger.info("Initializing engine components...")

        for component in self.components.values():
            await component.start()

        logger.success(
            f"{len(self.components)} components initialized."
        )

    async def shutdown(self) -> None:

        logger.info("Stopping engine components...")

        for component in reversed(
            list(self.components.values())
        ):
            await component.stop()

        logger.success("Engine shutdown complete.")

    def get(
        self,
        component_name: str,
    ) -> BaseComponent:

        return self.components[component_name]

    def list_components(self) -> list[str]:

        return list(self.components.keys())