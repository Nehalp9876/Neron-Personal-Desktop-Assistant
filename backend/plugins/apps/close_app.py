"""Close applications plugin."""

import subprocess

from backend.core.tool_manager import BaseTool, ToolManager
from backend.logger import logger


class CloseAppTool(BaseTool):
    """Tool for closing desktop applications."""

    name = "close_app"
    description = "Close a running application by name"

    async def execute(self, app_name: str, **kwargs) -> dict:
        """Close an application."""
        try:
            subprocess.run(f"taskkill /f /im {app_name}.exe", shell=True, capture_output=True)
            logger.info(f"Closed application: {app_name}")
            return {"success": True, "app": app_name}
        except Exception as e:
            logger.error(f"Failed to close app {app_name}: {e}")
            return {"success": False, "error": str(e)}


async def register_tools(tool_manager: ToolManager):
    """Register app tools."""
    tool_manager.register(CloseAppTool())
