"""
Digital Shadow Engine
Coordinator Agent

The primary orchestrator that delegates sub-tasks to other specialized agents.
"""

from __future__ import annotations

from typing import Any
from typing import Dict

from digital_shadow.agents.agent_manager import AgentManager
from digital_shadow.agents.agent_manager import BaseAgent
from digital_shadow.configs.logging import logger


class CoordinatorAgent(BaseAgent):
    """
    Manages the workflow between the Planner, Researcher, and Coding agents.
    """

    def __init__(self, name: str, agent_manager: AgentManager) -> None:
        super().__init__(name=name)
        self.agent_manager = agent_manager

    async def initialize(self) -> None:
        logger.info(f"Coordinator Agent '{self.name}' initialized.")

    async def execute(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Orchestrate a complex task end-to-end.
        """
        logger.info(f"Coordinator '{self.name}' starting complex workflow for task: {task}")
        
        # 1. Ask the Planner to break it down
        try:
            plan = await self.agent_manager.delegate_task("Planner", task)
        except Exception as e:
            logger.error(f"Coordinator failed to get a plan: {e}")
            raise

        if not isinstance(plan, list):
            raise ValueError("Planner did not return a valid list of steps.")

        results = {}
        # 2. Iterate through the plan and delegate to appropriate agents
        for i, step in enumerate(plan):
            logger.info(f"Coordinator executing Step {i+1}: {step}")
            
            # Simple heuristic for routing: 
            # If step contains "code", "write", "implement" -> Coding Agent
            # Else -> Researcher Agent
            target_agent = "Coder" if any(kw in step.lower() for kw in ["code", "write", "implement", "script"]) else "Researcher"
            
            step_context = {"previous_results": results}
            step_context.update(context)
            
            try:
                result = await self.agent_manager.delegate_task(target_agent, step, step_context)
                results[f"step_{i+1}"] = result
            except Exception as e:
                logger.error(f"Coordinator failed on step {i+1}: {e}")
                results[f"step_{i+1}"] = f"FAILED: {e}"
                # We could choose to halt or continue based on strictness
                
        logger.info(f"Coordinator '{self.name}' completed workflow.")
        return results

    async def shutdown(self) -> None:
        logger.info(f"Coordinator Agent '{self.name}' shutdown.")
