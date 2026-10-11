"""File read plugin."""

import os
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class ReadFileTool(BaseTool):
    """Tool for reading file contents."""

    name = "read_file"
    description = "Read the contents of a text file"

    parameters = [
        ToolParameter(
            name="path",
            type="string",
            description="Full path of the file to read",
            required=True,
        ),
        ToolParameter(
            name="limit",
            type="integer",
            description="Maximum number of characters to read (optional)",
            required=False,
            default=0,
        ),
    ]

    async def execute(self, path: str, limit: int = 0, **kwargs) -> ToolResult:
        """Read a file, optionally limiting character count."""
        try:
            file_path = Path(path)
            if not file_path.is_file():
                msg = f"File not found: {path}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            content = file_path.read_text(encoding="utf-8")
            if limit > 0 and len(content) > limit:
                content = content[:limit] + "\n... [truncated]"
            logger.info(f"Read file: {path} ({len(content)} chars)")
            return ToolResult.ok(
                message=f"Read file: {path}",
                data={"path": str(file_path), "content": content},
            )
        except UnicodeDecodeError:
            msg = f"Cannot read binary file: {path}"
            logger.warning(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to read '{path}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(ReadFileTool())

