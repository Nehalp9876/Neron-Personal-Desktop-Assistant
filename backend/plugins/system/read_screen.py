"""Screen reading (screenshot + OCR) plugin."""

from typing import Any

from backend.core.tool import BaseTool
from backend.core.tool_result import ToolResult
from backend.vision.ocr import OCR


class ReadScreenTool(BaseTool):
    """Capture the current screen and extract visible text via OCR."""

    name = "read_screen"
    description = "Capture the current screen and extract visible text using OCR."
    parameters = []

    def __init__(self) -> None:
        self._ocr = OCR()

    async def execute(self, **params: Any) -> ToolResult:
        try:
            from PIL import ImageGrab
        except ImportError:
            return ToolResult.fail(message="Pillow (PIL.ImageGrab) is not installed")

        try:
            image = ImageGrab.grab()
            text = self._ocr.extract_text(image)
            if not text:
                return ToolResult.ok(message="Screen captured, but no readable text was detected.", data={"text": ""})
            return ToolResult.ok(message=text[:2000], data={"text": text})
        except Exception as e:
            return ToolResult.fail(message=f"Failed to read screen: {e}")


async def register_tools(tool_manager: Any) -> None:
    """Register the read_screen tool."""
    tool_manager.register(ReadScreenTool())
