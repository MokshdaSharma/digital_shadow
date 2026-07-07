"""
Digital Shadow Engine
Long-Term Memory

Persistent memory system utilizing vector embeddings for semantic search and retrieval.
"""

from __future__ import annotations

from typing import List

from digital_shadow.embeddings.retrieval.retriever import SemanticRetriever
from digital_shadow.memory.base_memory import BaseMemory
from digital_shadow.memory.models.memory_record import MemoryRecord


class LongTermMemory(BaseMemory):
    """
    Long-Term Memory backed by a Vector Database for semantic search.
    """

    def __init__(self, retriever: SemanticRetriever) -> None:
        self.retriever = retriever

    async def store(self, memory: MemoryRecord) -> None:
        """
        Store a memory record by indexing its embedding in the vector store.
        """
        await self.retriever.index_memory(memory)

    async def retrieve(self, query: str, limit: int = 10) -> List[MemoryRecord]:
        """
        Perform a semantic search against the vector database.
        """
        return await self.retriever.search(query, limit=limit)

    async def delete(self, memory_id: str) -> None:
        """
        Delete a memory by its ID. (Requires extending vector store to delete by ID)
        """
        # Qdrant client supports delete, but we must implement it on the store first
        # For this phase, we skip direct deletion from long-term memory
        raise NotImplementedError("Direct deletion from LongTermMemory is not yet implemented.")

    async def clear(self) -> None:
        """
        Clear the entire long-term memory.
        """
        raise NotImplementedError("Clearing LongTermMemory is not yet implemented.")