"""
Digital Shadow Engine
Digital Twin Simulator

Simulates scenarios against the digital persona.
"""

from __future__ import annotations

from digital_shadow.configs.logging import logger
from digital_shadow.llm.base_llm import LLMProvider
from digital_shadow.personality.personality_engine import PersonalityEngine


class DigitalTwinSimulator:
    """
    Simulates how the persona would respond in hypothetical scenarios.
    """

    def __init__(self, personality: PersonalityEngine, llm_provider: LLMProvider) -> None:
        self.personality = personality
        self.llm = llm_provider

    async def simulate_scenario(self, scenario_description: str) -> str:
        """
        Run a "What-If" scenario against the digital twin.
        """
        profile = self.personality.get_profile_summary()
        
        system_prompt = (
            "You are simulating a digital twin. Given the following personality profile, "
            "describe exactly how this persona would react to the hypothetical scenario.\n\n"
            f"{profile}"
        )
        
        try:
            response = await self.llm.generate(
                prompt=scenario_description,
                system_prompt=system_prompt,
                temperature=0.7
            )
            logger.info("Successfully simulated scenario.")
            return response.text
        except Exception as e:
            logger.error(f"Simulation failed: {e}")
            return "Simulation failed."
