"""
Digital Shadow Engine
Semantic Retriever
"""

from __future__ import annotations

from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.embeddings.base_embedding import BaseEmbeddingProvider
from digital_shadow.memory.models.memory_record import MemoryRecord
from digital_shadow.storage.vector_store import BaseVectorStore


class SemanticRetriever:
    """
    Manages generating embeddings for text and retrieving similar concepts from the Vector Store.
    """

    def __init__(self, embedder: BaseEmbeddingProvider, vector_store: BaseVectorStore, collection_name: str = "semantic_memory") -> None:
        self.embedder = embedder
        self.vector_store = vector_store
        self.collection_name = collection_name

    async def initialize(self) -> None:
        """
        Ensure vector store is connected and collection is ready.
        """
        await self.vector_store.connect()
        await self.vector_store.create_collection(self.collection_name, self.embedder.dimensions)
        logger.info(f"SemanticRetriever initialized on collection: {self.collection_name}")

    async def index_memory(self, memory: MemoryRecord) -> None:
        """
        Generate embedding for a memory and store it in the vector database.
        """
        if not memory.embedding:
            memory.embedding = await self.embedder.embed_text(memory.content)
            
        await self.vector_store.add(
            collection_name=self.collection_name,
            vectors=[memory.embedding],
            payloads=[memory.to_dict()],
            ids=[memory.id]
        )
        logger.debug(f"Indexed memory {memory.id} to vector store.")

    async def search(self, query: str, limit: int = 5) -> List[MemoryRecord]:
        """
        Embed the query and retrieve matching MemoryRecords.
        """
        query_embedding = await self.embedder.embed_text(query)
        
        results = await self.vector_store.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=limit
        )
        
        records = []
        for result in results:
            # We must strip the meta fields _score and _id before reconstructing MemoryRecord
            score = result.pop("_score", 0.0)
            result.pop("_id", None)
            
            # Use the class method to construct
            record = MemoryRecord.from_dict(result)
            # You could potentially store the score in the metadata if needed
            record.metadata["retrieval_score"] = score
            records.append(record)
            
        return records