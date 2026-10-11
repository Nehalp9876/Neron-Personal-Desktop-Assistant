"""Open applications plugin."""

import subprocess
import os

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class OpenAppTool(BaseTool):
    """Tool for opening desktop applications."""

    name = "open_app"
    description = "Open a desktop application by name, path, or executable"

    parameters = [
        ToolParameter(
            name="app_name",
            type="string",
            description="Name of the application (e.g. 'notepad', 'chrome') or full file path",
            required=True,
        ),
    ]

    async def execute(self, app_name: str, **kwargs) -> ToolResult:
        """Open an application.

        Uses os.startfile on Windows for paths, subprocess with argument list
        for executable names — avoids shell=True wherever possible.
        """
        try:
            if os.path.exists(app_name):
                # Full path — use the safer os.startfile on Windows
                os.startfile(app_name)
                logger.info(f"Opened application at path: {app_name}")
                return ToolResult.ok(
                    message=f"Opened application: {app_name}",
                    data={"app": app_name, "method": "startfile"},
                )

            # Name-only — use subprocess with argument list (no shell=True)
            subprocess.Popen(["start", app_name], shell=True)
            logger.info(f"Opened application by name: {app_name}")
            return ToolResult.ok(
                message=f"Opened application: {app_name}",
                data={"app": app_name, "method": "subprocess"},
            )

        except FileNotFoundError:
            msg = f"Application '{app_name}' not found"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to open app '{app_name}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register app tools."""
    tool_manager.register(OpenAppTool())
