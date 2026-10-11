"""Screen brightness control plugin."""

from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger

try:
    import screen_brightness_control as sbc
    SBC_AVAILABLE = True
except ImportError:
    SBC_AVAILABLE = False


class BrightnessControlTool(BaseTool):
    """Tool for controlling screen brightness."""

    name = "set_brightness"
    description = "Set screen brightness level (0-100) or get current level"

    parameters = [
        ToolParameter(
            name="level",
            type="integer",
            description="Brightness level from 0 to 100",
            required=False,
            default=None,
        ),
    ]

    async def execute(self, level: int | None = None, **kwargs) -> ToolResult:
        """Control screen brightness."""
        try:
            if not SBC_AVAILABLE:
                return ToolResult.fail(message="screen-brightness-control not installed")

            if level is not None:
                clamped = max(0, min(100, level))
                sbc.set_brightness(clamped)
                logger.info(f"Set brightness to {clamped}%")
                return ToolResult.ok(message=f"Set brightness to {clamped}%", data={"level": clamped})

            current = sbc.get_brightness()
            if current:
                logger.info(f"Current brightness: {current[0]}%")
                return ToolResult.ok(message=f"Current brightness: {current[0]}%", data={"level": current[0]})
            return ToolResult.ok(message="Brightness query returned no values", data={"level": None})

        except Exception as e:
            msg = f"Failed to control brightness: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register system tools."""
    tool_manager.register(BrightnessControlTool())

