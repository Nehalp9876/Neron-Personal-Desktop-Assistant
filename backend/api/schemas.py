"""Pydantic schemas for API request/response validation."""

from pydantic import BaseModel, Field
from typing import Any


class TaskRequest(BaseModel):
    """Request schema for processing a task."""
    task: str = Field(..., description="The user task to process")
    session_id: str | None = Field(None, description="Optional session ID for continuing a conversation")


class StepResult(BaseModel):
    """Result of a single plan step execution."""
    success: bool
    message: str = ""
    data: dict[str, Any] = Field(default_factory=dict)
    error: str | None = None


class TaskResponse(BaseModel):
    """Response schema for a processed task."""
    plan: dict[str, Any] = Field(default_factory=dict)
    results: list[dict[str, Any]] = Field(default_factory=list)


class ToolInfo(BaseModel):
    """Basic tool metadata for listing."""
    name: str
    description: str


class ToolListResponse(BaseModel):
    """Response schema for listing tools."""
    tools: list[ToolInfo]
    total: int


class HealthResponse(BaseModel):
    """Response schema for health check."""
    message: str
    status: str
