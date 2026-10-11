"""Core agent modules.

Exports the primary building blocks used by the agent:
    - BaseTool, ToolParameter, ToolMetadata (from .tool)
    - ToolResult (from .tool_result)
    - ToolManager, ToolExecutionError, ToolValidationError, PluginNotFoundError
"""

from backend.core.tool import BaseTool, ToolParameter, ToolMetadata
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.core.exceptions import ToolExecutionError, ToolValidationError, PluginNotFoundError
from backend.core.executor import Executor
from backend.core.planner import Planner
from backend.core.agent import Agent
from backend.core.event_bus import EventBus
from backend.core.session import SessionManager
from backend.core.context import ContextManager

__all__ = [
    "BaseTool",
    "ToolParameter",
    "ToolMetadata",
    "ToolResult",
    "ToolManager",
    "ToolExecutionError",
    "ToolValidationError",
    "PluginNotFoundError",
    "Executor",
    "Planner",
    "Agent",
    "EventBus",
    "SessionManager",
    "ContextManager",
]
