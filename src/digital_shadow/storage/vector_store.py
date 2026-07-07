"""
Digital Shadow Engine
Vector Store Interface and Qdrant Implementation
"""

from __future__ import annotations

import uuid
from abc import ABC
from abc import abstractmethod
from typing import Any
from typing import Dict
from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import DigitalShadowError

try:
    from qdrant_client import AsyncQdrantClient
    from qdrant_client.models import PointStruct
    from qdrant_client.models import Distance
    from qdrant_client.models import VectorParams
except ImportError:
    AsyncQdrantClient = None


class VectorStoreError(DigitalShadowError):
    pass


class BaseVectorStore(ABC):
    """
    Abstract interface for vector databases.
    """

    @abstractmethod
    async def connect(self) -> None:
        pass

    @abstractmethod
    async def create_collection(self, collection_name: str, dimensions: int) -> None:
        pass

    @abstractmethod
    async def add(self, collection_name: str, vectors: List[List[float]], payloads: List[Dict[str, Any]], ids: List[str] | None = None) -> None:
        pass

    @abstractmethod
    async def search(self, collection_name: str, query_vector: List[float], limit: int = 5) -> List[Dict[str, Any]]:
        pass


class QdrantStore(BaseVectorStore):
    """
    Qdrant asynchronous vector store implementation.
    """

    def __init__(self, host: str = "localhost", port: int = 6333, location: str = ":memory:") -> None:
        if AsyncQdrantClient is None:
            raise VectorStoreError("qdrant-client not installed.")
        
        self.location = location
        self.host = host
        self.port = port
        self.client: AsyncQdrantClient | None = None

    async def connect(self) -> None:
        try:
            if self.location == ":memory:":
                self.client = AsyncQdrantClient(location=":memory:")
            else:
                self.client = AsyncQdrantClient(host=self.host, port=self.port)
            logger.info("Connected to Qdrant Vector Store.")
        except Exception as e:
            raise VectorStoreError(f"Failed to connect to Qdrant: {e}")

    async def create_collection(self, collection_name: str, dimensions: int) -> None:
        if not self.client:
            raise VectorStoreError("Qdrant client not connected.")
            
        exists = await self.client.collection_exists(collection_name)
        if not exists:
            await self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(size=dimensions, distance=Distance.COSINE),
            )
            logger.info(f"Created Qdrant collection: {collection_name}")

    async def add(self, collection_name: str, vectors: List[List[float]], payloads: List[Dict[str, Any]], ids: List[str] | None = None) -> None:
        if not self.client:
            raise VectorStoreError("Qdrant client not connected.")
            
        if not ids:
            ids = [str(uuid.uuid4()) for _ in vectors]
            
        points = [
            PointStruct(id=point_id, vector=vector, payload=payload)
            for point_id, vector, payload in zip(ids, vectors, payloads)
        ]
        
        await self.client.upsert(
            collection_name=collection_name,
            points=points
        )

    async def search(self, collection_name: str, query_vector: List[float], limit: int = 5) -> List[Dict[str, Any]]:
        if not self.client:
            raise VectorStoreError("Qdrant client not connected.")
            
        search_result = await self.client.query_points(
            collection_name=collection_name,
            query=query_vector,
            limit=limit,
        )
        
        # Return payloads enriched with score and id
        results = []
        for hit in search_result.points:
            payload = hit.payload or {}
            payload["_score"] = hit.score
            payload["_id"] = str(hit.id)
            results.append(payload)
            
        return results