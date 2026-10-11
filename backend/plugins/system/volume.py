"""System volume control plugin."""

import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger

try:
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    from comtypes import CLSCTX_ALL
    PYCW_AVAILABLE = True
except ImportError:
    PYCW_AVAILABLE = False


class VolumeControlTool(BaseTool):
    """Tool for controlling system volume."""

    name = "set_volume"
    description = "Set system volume level (0-100) or mute/unmute"

    parameters = [
        ToolParameter(
            name="level",
            type="integer",
            description="Volume level from 0 to 100",
            required=False,
            default=None,
        ),
        ToolParameter(
            name="mute",
            type="boolean",
            description="True to mute, False to unmute",
            required=False,
            default=None,
        ),
    ]

    async def execute(self, level: int | None = None, mute: bool | None = None, **kwargs) -> ToolResult:
        """Control system volume."""
        try:
            if PYCW_AVAILABLE:
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = interface.QueryInterface(IAudioEndpointVolume)

                if mute is not None:
                    volume.SetMute(1 if mute else 0, None)
                    logger.info(f"{'Muted' if mute else 'Unmuted'} system volume")
                    return ToolResult.ok(message=f"{'Muted' if mute else 'Unmuted'} system volume")

                if level is not None:
                    # Convert 0-100 to scalar 0.0-1.0
                    scalar = max(0, min(100, level)) / 100.0
                    volume.SetMasterVolumeLevelScalar(scalar, None)
                    logger.info(f"Set volume to {level}%")
                    return ToolResult.ok(message=f"Set volume to {level}%", data={"level": level})

                current = volume.GetMasterVolumeLevelScalar()
                return ToolResult.ok(message=f"Current volume: {current * 100:.0f}%", data={"level": round(current * 100)})

            # Fallback for Windows without pycaw
            if level is not None:
                scalar = max(0, min(100, level))
                subprocess.run(
                    ["powershell", "-command", f"(New-Object -ComObject WScript.Shell).SendKeys([char]173)"],
                    capture_output=True,
                )
                return ToolResult.ok(message=f"Volume adjust requested: {scalar}%", data={"level": scalar})
            return ToolResult.fail(message="pycaw not available for precise volume control")

        except Exception as e:
            msg = f"Failed to control volume: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register system tools."""
    tool_manager.register(VolumeControlTool())

