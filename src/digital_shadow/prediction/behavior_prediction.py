"""
Digital Shadow Engine
Behavior Prediction

Predicts the human counterpart's next actions based on historical data.
"""

from __future__ import annotations

from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.llm.base_llm import LLMProvider
from digital_shadow.memory.models.memory_record import MemoryRecord


class BehaviorPredictionEngine:
    """
    Analyzes recent timeline events to predict what the user will do next.
    """

    def __init__(self, llm_provider: LLMProvider) -> None:
        self.llm = llm_provider

    async def predict_next_action(self, recent_events: List[MemoryRecord]) -> str:
        """
        Uses an LLM to predict the user's next action based on recent timeline events.
        """
        if not recent_events:
            return "Insufficient data to predict next action."
            
        context = "\n".join([f"- {r.timestamp}: {r.content}" for r in recent_events if r.timestamp])
        
        system_prompt = (
            "You are a predictive analytics engine. Analyze the following sequence of user actions "
            "and predict the most likely next action the user will take. Keep your prediction concise."
        )
        
        try:
            response = await self.llm.generate(
                prompt=f"Recent Actions:\n{context}",
                system_prompt=system_prompt,
                temperature=0.4
            )
            logger.info("Generated behavior prediction.")
            return response.text
        except Exception as e:
            logger.error(f"Prediction failed: {e}")
            return "Prediction engine unavailable."
