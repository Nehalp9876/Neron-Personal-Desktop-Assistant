"""VS Code integration plugin."""

import os
import subprocess

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class VSCodeTool(BaseTool):
    """Tool for opening files or folders in VS Code."""

    name = "open_in_vscode"
    description = "Open a file or folder in VS Code"

    parameters = [
        ToolParameter(
            name="path",
            type="string",
            description="File or folder path to open",
            required=True,
        ),
    ]

    async def execute(self, path: str, **kwargs) -> ToolResult:
        """Open a path in VS Code."""
        try:
            if not os.path.exists(path):
                msg = f"Path not found: {path}"
                logger.warning(msg)
                return ToolResult.fail(message=msg, error=msg)

            subprocess.Popen(["code", path])
            logger.info(f"Opened in VS Code: {path}")
            return ToolResult.ok(
                message=f"Opened in VS Code: {path}",
                data={"path": path},
            )
        except FileNotFoundError:
            msg = "VS Code CLI ('code') not found in PATH"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to open in VS Code: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register coding tools."""
    tool_manager.register(VSCodeTool())

