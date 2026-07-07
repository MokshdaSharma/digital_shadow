"""
Digital Shadow Engine
Personality Engine

Maintains the core traits, emotional state, and persona of the digital shadow.
"""

from __future__ import annotations

from typing import Dict

from digital_shadow.configs.logging import logger


class PersonalityEngine:
    """
    Models the digital twin's personality traits and current emotional state.
    """

    def __init__(self) -> None:
        self.traits: Dict[str, float] = {
            "openness": 0.5,
            "conscientiousness": 0.5,
            "extraversion": 0.5,
            "agreeableness": 0.5,
            "neuroticism": 0.5,
        }
        self.current_emotion: str = "neutral"

    async def update_trait(self, trait: str, value: float) -> None:
        """
        Update a core personality trait (0.0 to 1.0).
        """
        if trait in self.traits:
            self.traits[trait] = max(0.0, min(1.0, value))
            logger.debug(f"Updated personality trait {trait} to {self.traits[trait]}")
        else:
            raise ValueError(f"Unknown personality trait: {trait}")

    async def set_emotion(self, emotion: str) -> None:
        """
        Set the current emotional state.
        """
        self.current_emotion = emotion
        logger.info(f"Digital Shadow emotional state shifted to: {emotion}")

    def get_profile_summary(self) -> str:
        """
        Return a textual summary of the current personality profile for LLM prompting.
        """
        summary = (
            f"Current Emotional State: {self.current_emotion}.\n"
            f"Personality Traits (Big Five):\n"
        )
        for trait, val in self.traits.items():
            summary += f"- {trait.capitalize()}: {val:.2f}/1.0\n"
            
        return summary
