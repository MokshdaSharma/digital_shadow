"""
Digital Shadow Engine
Monte Carlo Simulator

Runs stochastic simulations for potential future paths.
"""

from __future__ import annotations

import random
from typing import Dict
from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.simulation.digital_twin import DigitalTwinSimulator


class MonteCarloSimulator:
    """
    Executes multiple variations of a scenario to determine the most probable outcome.
    """

    def __init__(self, twin_simulator: DigitalTwinSimulator) -> None:
        self.twin_simulator = twin_simulator

    async def run_simulation(self, base_scenario: str, iterations: int = 3) -> Dict[str, Any]:
        """
        Run the scenario multiple times with slight trait variations to see range of responses.
        """
        logger.info(f"Running Monte Carlo simulation ({iterations} iterations)...")
        results = []
        
        # Save baseline traits
        original_traits = self.twin_simulator.personality.traits.copy()
        
        for i in range(iterations):
            # Apply slight stochastic variance to traits (noise +/- 10%)
            for trait in self.twin_simulator.personality.traits:
                noise = random.uniform(-0.1, 0.1)
                await self.twin_simulator.personality.update_trait(trait, original_traits[trait] + noise)
                
            response = await self.twin_simulator.simulate_scenario(base_scenario)
            results.append({"iteration": i + 1, "response": response})
            
        # Restore baseline traits
        self.twin_simulator.personality.traits = original_traits
        
        return {
            "scenario": base_scenario,
            "iterations": iterations,
            "results": results
        }
