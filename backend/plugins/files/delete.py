"""File deletion plugin."""

import os
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class DeleteFileTool(BaseTool):
    """Tool for deleting files or directories."""

    name = "delete_file"
    description = "Delete a file or empty directory at the specified path"

    parameters = [
        ToolParameter(
            name="path",
            type="string",
            description="Full path of the file or directory to delete",
            required=True,
        ),
    ]

    async def execute(self, path: str, **kwargs) -> ToolResult:
        """Delete a file or directory."""
        try:
            target = Path(path)
            if not target.exists():
                msg = f"Path not found: {path}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            if target.is_dir():
                target.rmdir()  # Only removes empty directories for safety
                message = f"Deleted directory: {path}"
            else:
                target.unlink()
                message = f"Deleted file: {path}"
            logger.info(message)
            return ToolResult.ok(message=message, data={"path": str(target)})
        except OSError as e:
            msg = f"Failed to delete '{path}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))
        except Exception as e:
            msg = f"Failed to delete '{path}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(DeleteFileTool())

