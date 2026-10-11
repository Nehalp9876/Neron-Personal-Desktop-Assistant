"""Close applications plugin."""

import subprocess

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class CloseAppTool(BaseTool):
    """Tool for closing running desktop applications."""

    name = "close_app"
    description = "Close a running application by its process name (without .exe suffix)"

    parameters = [
        ToolParameter(
            name="app_name",
            type="string",
            description="Name of the application process to close (e.g. 'notepad', 'chrome')",
            required=True,
        ),
    ]

    async def execute(self, app_name: str, **kwargs) -> ToolResult:
        """Close an application by terminating its process.

        Uses taskkill with argument list (no shell=True) on Windows.
        The .exe suffix is appended automatically if not provided.
        """
        try:
            # Ensure .exe suffix for taskkill
            process_name = app_name if app_name.lower().endswith(".exe") else f"{app_name}.exe"

            result = subprocess.run(
                ["taskkill", "/f", "/im", process_name],
                capture_output=True,
                text=True,
                timeout=10,
            )

            if result.returncode == 0:
                logger.info(f"Closed application: {app_name}")
                return ToolResult.ok(
                    message=f"Closed application: {app_name}",
                    data={"app": app_name},
                )

            # taskkill returns non-zero if process not found or access denied
            error_msg = result.stderr.strip() or f"Failed to close '{app_name}' (exit code {result.returncode})"
            logger.warning(f"Failed to close app '{app_name}': {error_msg}")
            return ToolResult.fail(
                message=f"Could not close '{app_name}'",
                error=error_msg,
            )

        except subprocess.TimeoutExpired:
            msg = f"Timed out while trying to close '{app_name}'"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except FileNotFoundError:
            msg = "taskkill not found — are you on Windows?"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to close app '{app_name}': {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register app tools."""
    tool_manager.register(CloseAppTool())
