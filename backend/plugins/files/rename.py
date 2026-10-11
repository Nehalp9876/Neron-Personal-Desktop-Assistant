"""File rename plugin."""

import os
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class RenameFileTool(BaseTool):
    """Tool for renaming files or directories."""

    name = "rename_file"
    description = "Rename a file or directory from old_path to new_path"

    parameters = [
        ToolParameter(
            name="old_path",
            type="string",
            description="Current path of the file or directory",
            required=True,
        ),
        ToolParameter(
            name="new_path",
            type="string",
            description="New path (name) for the file or directory",
            required=True,
        ),
    ]

    async def execute(self, old_path: str, new_path: str, **kwargs) -> ToolResult:
        """Rename a file or directory."""
        try:
            src = Path(old_path)
            dst = Path(new_path)
            if not src.exists():
                msg = f"Source path not found: {old_path}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)
            if dst.exists():
                msg = f"Destination already exists: {new_path}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            src.rename(dst)
            logger.info(f"Renamed '{old_path}' to '{new_path}'")
            return ToolResult.ok(
                message=f"Renamed to {new_path}",
                data={"old_path": str(src), "new_path": str(dst)},
            )
        except Exception as e:
            msg = f"Failed to rename '{old_path}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(RenameFileTool())

