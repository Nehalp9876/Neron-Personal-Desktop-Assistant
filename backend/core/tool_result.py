"""Standardized result type for all tool executions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolResult:
    """Standardized return type for every plugin tool execution.

    Attributes:
        success: Whether the tool completed successfully.
        message: Human-readable summary of what happened.
        data: Optional structured payload returned by the tool.
        error: Error details if success is False.
    """

    success: bool
    message: str = ""
    data: dict[str, Any] | None = None
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize result to a plain dictionary (for JSON responses)."""
        return {
            "success": self.success,
            "message": self.message,
            "data": self.data if self.data is not None else {},
            "error": self.error,
        }

    @staticmethod
    def ok(message: str = "", data: dict[str, Any] | None = None) -> ToolResult:
        """Create a successful result."""
        return ToolResult(success=True, message=message, data=data)

    @staticmethod
    def fail(message: str = "", error: str | None = None) -> ToolResult:
        """Create a failure result."""
        return ToolResult(success=False, message=message, error=error or message)
