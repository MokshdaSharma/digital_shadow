"""
Processing Pipeline.

Responsible for sequential execution of processing stages.
"""

from __future__ import annotations

from typing import Any
from typing import Awaitable
from typing import Callable

from digital_shadow.configs.logging import logger

PipelineStage = Callable[[Any], Awaitable[Any]]


class Pipeline:

    def __init__(self) -> None:

        self._stages: list[PipelineStage] = []

    def add_stage(
        self,
        stage: PipelineStage,
    ) -> None:

        self._stages.append(stage)

        logger.debug(
            f"Pipeline stage added: {stage.__name__}"
        )

    async def execute(
        self,
        payload: Any,
    ) -> Any:

        result = payload

        for stage in self._stages:
            result = await stage(result)

        return result

    def clear(self) -> None:
        self._stages.clear()

    @property
    def stage_count(self) -> int:
        return len(self._stages)