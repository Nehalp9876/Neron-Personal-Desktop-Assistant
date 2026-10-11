"""WebSocket endpoints for real-time Neron communication."""

import asyncio
import json
from typing import Any

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from backend.logger import logger

router = APIRouter()


class ConnectionManager:
    """Manages active WebSocket connections."""

    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"WebSocket connected. Active: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"WebSocket disconnected. Active: {len(self.active_connections)}")

    async def send_message(self, websocket: WebSocket, message: dict[str, Any]):
        await websocket.send_text(json.dumps(message))

    async def broadcast(self, message: dict[str, Any]):
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(message))
            except Exception as e:
                logger.error(f"Broadcast failed: {e}")
                self.disconnect(connection)


manager = ConnectionManager()


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time agent communication."""
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            logger.info(f"WebSocket message: {message.get('type', 'unknown')}")

            # Acknowledge receipt
            await manager.send_message(
                websocket,
                {"type": "ack", "message": "Message received"},
            )

            # Handle streaming responses
            if message.get("type") == "task":
                task = message.get("task", "")
                await manager.send_message(
                    websocket,
                    {"type": "processing", "task": task},
                )
                # Simulated streaming for now
                for i in range(3):
                    await asyncio.sleep(0.5)
                    await manager.send_message(
                        websocket,
                        {"type": "chunk", "content": f"Processing part {i + 1}..."},
                    )
                await manager.send_message(
                    websocket,
                    {"type": "complete", "task": task},
                )

    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)

