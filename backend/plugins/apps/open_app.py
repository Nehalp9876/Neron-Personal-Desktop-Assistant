"""Open applications plugin."""

import subprocess
import os

from backend.core.tool_manager import BaseTool, ToolManager
from backend.logger import logger


class OpenAppTool(BaseTool):
    """Tool for opening desktop applications."""

    name = "open_app"
    description = "Open a desktop application by name or path"

    async def execute(self, app_name: str, **kwargs) -> dict:
        """Open an application."""
        try:
            if os.path.exists(app_name):
                os.startfile(app_name)
            else:
                subprocess.Popen(f"start {app_name}", shell=True)
            logger.info(f"Opened application: {app_name}")
            return {"success": True, "app": app_name}
        except Exception as e:
            logger.error(f"Failed to open app {app_name}: {e}")
            return {"success": False, "error": str(e)}


async def register_tools(tool_manager: ToolManager):
    """Register app tools."""
    tool_manager.register(OpenAppTool())
