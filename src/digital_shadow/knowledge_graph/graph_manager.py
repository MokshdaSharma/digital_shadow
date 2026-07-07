"""
Digital Shadow Engine
Knowledge Graph Manager

High-level manager for orchestrating graph operations.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import List
from typing import Optional

from digital_shadow.configs.logging import logger
from digital_shadow.knowledge_graph.models.edge import Edge
from digital_shadow.knowledge_graph.models.node import Node
from digital_shadow.storage.graph_store import GraphStore


class KnowledgeGraphManager:
    """
    Manages the Knowledge Graph lifecycle and operations.
    Wraps the underlying GraphStore.
    """

    def __init__(self, store: GraphStore) -> None:
        self.store = store

    async def initialize(self) -> None:
        """
        Connect to the underlying graph database.
        """
        await self.store.connect()
        logger.info("Knowledge Graph Manager initialized.")

    async def shutdown(self) -> None:
        """
        Disconnect from the graph database.
        """
        await self.store.disconnect()
        logger.info("Knowledge Graph Manager shutdown.")

    async def add_entity(self, node: Node) -> None:
        """
        Add a Node entity to the graph.
        """
        await self.store.add_node(
            node_id=node.id,
            labels=[node.type],
            properties=node.properties,
        )
        logger.debug(f"Added node to Knowledge Graph: {node.id}")

    async def add_relation(self, edge: Edge) -> None:
        """
        Add an Edge relationship to the graph.
        """
        await self.store.add_relationship(
            source=edge.source_id,
            target=edge.target_id,
            relationship=edge.relationship_type,
            properties=edge.properties,
        )
        logger.debug(
            f"Added edge to Knowledge Graph: {edge.source_id} -[{edge.relationship_type}]-> {edge.target_id}"
        )

    async def get_entity(self, node_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a node by its ID.
        """
        return await self.store.get_node(node_id)

    async def find_connection(self, source_id: str, target_id: str) -> List[str]:
        """
        Find a path between two nodes.
        """
        return await self.store.find_path(source_id, target_id)

    async def remove_entity(self, node_id: str) -> None:
        """
        Delete a node from the graph.
        """
        await self.store.delete_node(node_id)
        logger.debug(f"Removed node from Knowledge Graph: {node_id}")
