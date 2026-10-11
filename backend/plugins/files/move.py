"""File move plugin."""

import shutil
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class MoveFileTool(BaseTool):
    """Tool for moving files or directories."""

    name = "move_file"
    description = "Move a file or directory from source to destination"

    parameters = [
        ToolParameter(
            name="source",
            type="string",
            description="Current path of the file or directory",
            required=True,
        ),
        ToolParameter(
            name="destination",
            type="string",
            description="Destination path (directory or new filename)",
            required=True,
        ),
    ]

    async def execute(self, source: str, destination: str, **kwargs) -> ToolResult:
        """Move a file or directory."""
        try:
            src = Path(source)
            dst = Path(destination)
            if not src.exists():
                msg = f"Source not found: {source}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            # If destination is a directory, preserve the source filename
            if dst.is_dir():
                dst = dst / src.name

            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            logger.info(f"Moved '{source}' to '{dst}'")
            return ToolResult.ok(
                message=f"Moved to {dst}",
                data={"source": str(src), "destination": str(dst)},
            )
        except Exception as e:
            msg = f"Failed to move '{source}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(MoveFileTool())

