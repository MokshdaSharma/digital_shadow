"""
Digital Shadow Engine
WebSocket Manager

Handles real-time, bi-directional communication between clients and the engine.
"""

from __future__ import annotations

from typing import Dict
from typing import List

from fastapi import WebSocket
from fastapi import WebSocketDisconnect

from digital_shadow.configs.logging import logger


class ConnectionManager:
    """
    Manages active WebSocket connections.
    """

    def __init__(self) -> None:
        self.active_connections: List[WebSocket] = []
        self.user_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, client_id: str) -> None:
        """
        Accept a new websocket connection.
        """
        await websocket.accept()
        self.active_connections.append(websocket)
        self.user_connections[client_id] = websocket
        logger.info(f"WebSocket Client #{client_id} connected.")

    def disconnect(self, websocket: WebSocket, client_id: str) -> None:
        """
        Remove a disconnected websocket.
        """
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        
        if client_id in self.user_connections:
            del self.user_connections[client_id]
            
        logger.info(f"WebSocket Client #{client_id} disconnected.")

    async def send_personal_message(self, message: str, client_id: str) -> None:
        """
        Send a message to a specific client.
        """
        websocket = self.user_connections.get(client_id)
        if websocket:
            await websocket.send_text(message)

    async def broadcast(self, message: str) -> None:
        """
        Send a message to all connected clients.
        """
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Failed to broadcast to a client: {e}")


manager = ConnectionManager()
