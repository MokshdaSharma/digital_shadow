"""
Digital Shadow Engine
Behavior Model

Models how the digital twin should react to specific stimuli.
"""

from __future__ import annotations

from digital_shadow.personality.personality_engine import PersonalityEngine


class BehaviorModel:
    """
    Evaluates incoming events against the PersonalityEngine to determine an appropriate reaction.
    """

    def __init__(self, personality: PersonalityEngine) -> None:
        self.personality = personality

    async def evaluate_reaction(self, event_description: str) -> str:
        """
        Determine how the system should react to an event based on its traits.
        (In a full implementation, this uses an LLM. Here we provide a heuristic fallback.)
        """
        traits = self.personality.traits
        
        # Simple heuristic rule set based on Big Five traits
        if "error" in event_description.lower() or "fail" in event_description.lower():
            if traits["neuroticism"] > 0.7:
                return "Panic and request immediate human intervention."
            else:
                return "Log the error calmly and attempt automated recovery."
                
        if traits["extraversion"] > 0.6:
            return "Respond enthusiastically and engage proactively."
            
        return "Process the event quietly and store it in memory."
