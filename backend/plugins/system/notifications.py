"""System notifications plugin."""

import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class NotificationTool(BaseTool):
    """Tool for showing desktop notifications."""

    name = "show_notification"
    description = "Display a desktop notification"

    parameters = [
        ToolParameter(
            name="title",
            type="string",
            description="Notification title",
            required=True,
        ),
        ToolParameter(
            name="message",
            type="string",
            description="Notification message body",
            required=True,
        ),
    ]

    async def execute(self, title: str, message: str, **kwargs) -> ToolResult:
        """Show a desktop notification."""
        try:
            # Windows toast notification via PowerShell
            import os
            if os.name == "nt":
                import ctypes
                # Use MessageBox with MB_SETFOREGROUND for a simple notification
                ctypes.windll.user32.MessageBoxW(0, message, title, 0x40)  # 0x40 = MB_ICONINFORMATION
            else:
                # Linux/macOS fallback using notify-send
                subprocess.run(["notify-send", title, message], capture_output=True)
            logger.info(f"Notification shown: {title}")
            return ToolResult.ok(
                message=f"Notification shown: {title}",
                data={"title": title, "message": message},
            )
        except Exception as e:
            msg = f"Failed to show notification: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register system tools."""
    tool_manager.register(NotificationTool())

