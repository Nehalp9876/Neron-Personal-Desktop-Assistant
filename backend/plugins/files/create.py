"""File creation plugin."""

import os
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class CreateFileTool(BaseTool):
    """Tool for creating new files."""

    name = "create_file"
    description = "Create a new file at the specified path with optional content"

    parameters = [
        ToolParameter(
            name="path",
            type="string",
            description="Full path where the file should be created",
            required=True,
        ),
        ToolParameter(
            name="content",
            type="string",
            description="Content to write to the file",
            required=False,
            default="",
        ),
    ]

    async def execute(self, path: str, content: str = "", **kwargs) -> ToolResult:
        """Create a file with optional content."""
        try:
            file_path = Path(path)
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(content, encoding="utf-8")
            logger.info(f"Created file: {path}")
            return ToolResult.ok(
                message=f"Created file: {path}",
                data={"path": str(file_path), "size": len(content)},
            )
        except Exception as e:
            msg = f"Failed to create file '{path}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(CreateFileTool())

