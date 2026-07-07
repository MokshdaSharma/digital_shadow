"""
Digital Shadow Engine
Consolidation Engine

Background engine that evaluates and moves memories from short-term to long-term storage.
"""

from __future__ import annotations

import asyncio

from digital_shadow.configs.logging import logger
from digital_shadow.memory.long_term.long_term_memory import LongTermMemory
from digital_shadow.memory.short_term.short_term_memory import ShortTermMemory


class ConsolidationEngine:
    """
    Evaluates memories in ShortTermMemory and consolidates important ones into LongTermMemory.
    """

    def __init__(
        self,
        short_term: ShortTermMemory,
        long_term: LongTermMemory,
        importance_threshold: float = 0.6,
    ) -> None:
        self.short_term = short_term
        self.long_term = long_term
        self.importance_threshold = importance_threshold
        self._running = False

    async def start(self, interval_seconds: int = 300) -> None:
        """
        Start the background consolidation loop.
        """
        self._running = True
        logger.info("Consolidation Engine started.")
        while self._running:
            await asyncio.sleep(interval_seconds)
            await self.consolidate()

    async def stop(self) -> None:
        """
        Stop the background loop.
        """
        self._running = False
        logger.info("Consolidation Engine stopped.")

    async def consolidate(self) -> None:
        """
        Run a single consolidation pass.
        """
        logger.debug("Running memory consolidation pass...")
        
        valid_memories = await self.short_term.get_all_valid()
        consolidated_count = 0
        
        for memory in valid_memories:
            # Simple threshold check. In a more advanced system, an LLM would evaluate importance.
            if memory.importance >= self.importance_threshold:
                # Store in long-term memory (this generates vector embeddings)
                await self.long_term.store(memory)
                # Remove from short-term
                await self.short_term.delete(memory.id)
                consolidated_count += 1
                
        logger.info(f"Consolidated {consolidated_count} memories to Long-Term Storage.")