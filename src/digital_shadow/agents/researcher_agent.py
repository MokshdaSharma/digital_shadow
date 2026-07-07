"""
Digital Shadow Engine
Researcher Agent

Agent responsible for gathering information, querying APIs, and summarizing data.
"""

from __future__ import annotations

from typing import Any
from typing import Dict

from digital_shadow.agents.agent_manager import BaseAgent
from digital_shadow.configs.logging import logger
from digital_shadow.llm.base_llm import LLMProvider


class ResearcherAgent(BaseAgent):
    """
    Agent capable of summarizing documents and answering queries based on context.
    """

    def __init__(self, name: str, llm_provider: LLMProvider) -> None:
        super().__init__(name=name)
        self.llm = llm_provider

    async def initialize(self) -> None:
        logger.info(f"Researcher Agent '{self.name}' initialized.")

    async def execute(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Research the task using the provided context (e.g. RAG documents).
        """
        logger.debug(f"ResearcherAgent investigating: {task}")
        
        # In a real scenario, this agent would have tool-calling access to the web or search engines.
        # For now, it synthesizes the provided context.
        context_data = context.get("documents", "No additional context provided.")
        
        system_prompt = (
            "You are an expert Research Analyst. Use the provided context to answer the user's query "
            "accurately. If the context does not contain the answer, state that you do not know. "
            "Provide clear, concise, and structured summaries."
        )
        
        prompt = f"Context:\n{context_data}\n\nTask/Query:\n{task}"

        response = await self.llm.generate(
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=0.3,
        )

        return response.text

    async def shutdown(self) -> None:
        logger.info(f"Researcher Agent '{self.name}' shutdown.")
