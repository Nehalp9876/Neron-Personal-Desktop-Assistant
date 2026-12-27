"""Tool for launching desktop applications."""

import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult


class OpenAppTool(BaseTool):
    """Launches a desktop application by name or executable."""

    name = "open_app"
    description = "Open a Windows application by name (e.g., notepad, calc, chrome, code)."
    parameters = [
        ToolParameter(
            name="app_name",
            type="string",
            description="Name or executable of the application to open (e.g. 'notepad', 'calc')",
            required=True,
        )
    ]

    async def execute(self, **params: Any) -> ToolResult:
        app_name = str(params.get("app_name", "")).strip()
        if not app_name:
            return ToolResult.fail(message="app_name is required")
        try:
            subprocess.Popen(f'start "" "{app_name}"', shell=True)
            return ToolResult.ok(message=f"Opened {app_name}")
        except Exception as e:
            return ToolResult.fail(message=f"Failed to open {app_name}: {e}")
