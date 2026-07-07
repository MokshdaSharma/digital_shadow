"""
Digital Shadow Engine
Agent Manager

Manages the lifecycle and orchestration of autonomous agents.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import Optional

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import AgentError


class BaseAgent:
    """
    Abstract base class for all specialized agents.
    """
    def __init__(self, name: str) -> None:
        self.name = name

    async def initialize(self) -> None:
        pass

    async def execute(self, task: str, context: Dict[str, Any]) -> Any:
        raise NotImplementedError

    async def shutdown(self) -> None:
        pass


class AgentManager:
    """
    Orchestrates specialized agents.
    """

    def __init__(self) -> None:
        self._agents: Dict[str, BaseAgent] = {}

    def register_agent(self, agent: BaseAgent) -> None:
        """
        Register a new agent instance.
        """
        if agent.name in self._agents:
            raise AgentError(f"Agent '{agent.name}' is already registered.")
        
        self._agents[agent.name] = agent
        logger.debug(f"Registered agent: {agent.name}")

    def get_agent(self, name: str) -> BaseAgent:
        """
        Retrieve a registered agent by name.
        """
        agent = self._agents.get(name)
        if not agent:
            raise AgentError(f"Agent '{name}' not found.")
        return agent

    async def delegate_task(self, agent_name: str, task: str, context: Optional[Dict[str, Any]] = None) -> Any:
        """
        Delegate a specific task to an agent.
        """
        agent = self.get_agent(agent_name)
        logger.info(f"Delegating task to {agent_name}: {task}")
        
        context = context or {}
        try:
            result = await agent.execute(task, context)
            logger.info(f"Task completed by {agent_name}.")
            return result
        except Exception as e:
            logger.error(f"Task execution failed for {agent_name}: {e}")
            raise AgentError(f"Agent {agent_name} failed execution: {e}")

    async def initialize_all(self) -> None:
        for agent in self._agents.values():
            await agent.initialize()

    async def shutdown_all(self) -> None:
        for agent in self._agents.values():
            await agent.shutdown()
