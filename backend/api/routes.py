"""REST API routes for Neron."""

from fastapi import APIRouter, HTTPException
from typing import Any

from backend.api.schemas import (
    TaskRequest,
    TaskResponse,
    ToolListResponse,
    HealthResponse,
)
from backend.logger import logger


def _get_agent():
    """Lazily import the global agent to avoid circular imports."""
    from backend.app import agent
    return agent


router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(message="Neron is running", status="ok")


@router.post("/task", response_model=TaskResponse)
async def process_task(request: TaskRequest):
    """Process a task through the agent."""
    try:
        agent = _get_agent()
        result = await agent.process_task(request.task, request.session_id)
        return TaskResponse(**result)
    except Exception as e:
        logger.error(f"Task processing failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/tools", response_model=ToolListResponse)
async def list_tools():
    """List available tools."""
    agent = _get_agent()
    tools = agent.tool_manager.list_tools()
    return ToolListResponse(tools=tools, total=len(tools))


@router.get("/sessions/{session_id}/history")
async def get_session_history(session_id: str):
    """Get conversation history for a session."""
    agent = _get_agent()
    conversations = await agent.memory_manager.sqlite.get_conversations(session_id)
    return {"session_id": session_id, "conversations": conversations}
