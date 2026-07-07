"""
Digital Shadow Engine
Coding Agent

A specialized agent capable of writing and analyzing code.
"""

from __future__ import annotations

from typing import Any
from typing import Dict

from digital_shadow.agents.agent_manager import BaseAgent
from digital_shadow.configs.logging import logger
from digital_shadow.llm.base_llm import LLMProvider


class CodingAgent(BaseAgent):
    """
    Coding Agent implementation.
    """

    def __init__(self, name: str, llm_provider: LLMProvider) -> None:
        super().__init__(name=name)
        self.llm = llm_provider

    async def initialize(self) -> None:
        logger.info(f"Coding Agent '{self.name}' initialized.")

    async def execute(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Execute a coding task.
        """
        logger.debug(f"CodingAgent processing task: {task}")
        
        system_prompt = (
            "You are an expert software engineer and AI architect. "
            "Write production-grade code that adheres to SOLID principles."
        )

        response = await self.llm.generate(
            prompt=task,
            system_prompt=system_prompt,
            temperature=0.2,
        )

        return response

    async def shutdown(self) -> None:
        logger.info(f"Coding Agent '{self.name}' shutdown.")
