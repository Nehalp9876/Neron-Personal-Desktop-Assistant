"""File search plugin."""

import os
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class SearchFileTool(BaseTool):
    """Tool for searching files in a directory."""

    name = "search_file"
    description = "Search for files by name pattern within a directory"

    parameters = [
        ToolParameter(
            name="directory",
            type="string",
            description="Directory to search in",
            required=True,
        ),
        ToolParameter(
            name="pattern",
            type="string",
            description="Filename pattern to match (e.g. '*.py', '*report*')",
            required=True,
        ),
        ToolParameter(
            name="recursive",
            type="boolean",
            description="Search subdirectories recursively",
            required=False,
            default=False,
        ),
    ]

    async def execute(self, directory: str, pattern: str, recursive: bool = False, **kwargs) -> ToolResult:
        """Search for files matching a pattern."""
        try:
            root = Path(directory)
            if not root.is_dir():
                msg = f"Directory not found: {directory}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            iterator = root.rglob(pattern) if recursive else root.glob(pattern)
            matches = [str(p) for p in iterator if p.is_file()]
            logger.info(f"Found {len(matches)} files matching '{pattern}' in {directory}")
            return ToolResult.ok(
                message=f"Found {len(matches)} matching files",
                data={"matches": matches, "count": len(matches)},
            )
        except Exception as e:
            msg = f"Failed to search '{directory}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register file tools."""
    tool_manager.register(SearchFileTool())

