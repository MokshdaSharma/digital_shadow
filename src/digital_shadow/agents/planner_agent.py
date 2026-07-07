"""
Digital Shadow Engine
Planner Agent

Breaks down complex goals into executable task steps.
"""

from __future__ import annotations

import json
from typing import Any
from typing import Dict
from typing import List

from digital_shadow.agents.agent_manager import BaseAgent
from digital_shadow.configs.logging import logger
from digital_shadow.llm.base_llm import LLMProvider


class PlannerAgent(BaseAgent):
    """
    Agent responsible for reasoning and generating execution plans.
    """

    def __init__(self, name: str, llm_provider: LLMProvider) -> None:
        super().__init__(name=name)
        self.llm = llm_provider

    async def initialize(self) -> None:
        logger.info(f"Planner Agent '{self.name}' initialized.")

    async def execute(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Generate a multi-step plan for the given task.
        """
        logger.debug(f"PlannerAgent breaking down task: {task}")
        
        system_prompt = (
            "You are an expert AI Planner. Break down the user's high-level task into "
            "a sequential list of smaller, actionable sub-tasks. "
            "Respond ONLY with a valid JSON array of strings representing the steps."
        )

        response = await self.llm.generate(
            prompt=task,
            system_prompt=system_prompt,
            temperature=0.1,  # Low temperature for deterministic planning
        )

        # Parse the JSON response
        try:
            # Clean up markdown formatting if the LLM wrapped it
            clean_text = response.text.strip().removeprefix("```json").removesuffix("```").strip()
            plan: List[str] = json.loads(clean_text)
            logger.info(f"Generated {len(plan)} steps.")
            return plan
        except json.JSONDecodeError as e:
            logger.error(f"PlannerAgent failed to parse JSON: {response.text}")
            raise RuntimeError(f"Invalid plan format generated: {e}")

    async def shutdown(self) -> None:
        logger.info(f"Planner Agent '{self.name}' shutdown.")
