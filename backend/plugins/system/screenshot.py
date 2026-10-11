"""System screenshot plugin."""

import time
from pathlib import Path

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger

try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
except ImportError:
    PYAUTOGUI_AVAILABLE = False


class ScreenshotTool(BaseTool):
    """Tool for taking a screenshot of the screen."""

    name = "take_screenshot"
    description = "Take a screenshot and save it to a file"

    parameters = [
        ToolParameter(
            name="save_path",
            type="string",
            description="Where to save the screenshot (default: ./screenshots/)",
            required=False,
            default="",
        ),
    ]

    async def execute(self, save_path: str = "", **kwargs) -> ToolResult:
        """Take a screenshot."""
        try:
            if not PYAUTOGUI_AVAILABLE:
                return ToolResult.fail(message="pyautogui not installed")

            if not save_path:
                save_dir = Path("screenshots")
                save_dir.mkdir(exist_ok=True)
                save_path = str(save_dir / f"screenshot_{int(time.time())}.png")

            screenshot = pyautogui.screenshot()
            screenshot.save(save_path)
            logger.info(f"Screenshot saved to {save_path}")
            return ToolResult.ok(
                message=f"Screenshot saved to {save_path}",
                data={"path": save_path},
            )
        except Exception as e:
            msg = f"Failed to take screenshot: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register system tools."""
    tool_manager.register(ScreenshotTool())

