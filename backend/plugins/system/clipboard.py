"""Clipboard control plugin."""

from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger

try:
    import pyperclip
    PYPERCLIP_AVAILABLE = True
except ImportError:
    PYPERCLIP_AVAILABLE = False


class ClipboardTool(BaseTool):
    """Tool for reading and writing the clipboard."""

    name = "clipboard"
    description = "Read from or write to the system clipboard"

    parameters = [
        ToolParameter(
            name="text",
            type="string",
            description="Text to write to clipboard (omit to read current clipboard)",
            required=False,
            default=None,
        ),
    ]

    async def execute(self, text: str | None = None, **kwargs) -> ToolResult:
        """Read or write the clipboard."""
        try:
            if not PYPERCLIP_AVAILABLE:
                return ToolResult.fail(message="pyperclip not installed")

            if text is not None:
                pyperclip.copy(text)
                logger.info("Copied text to clipboard")
                return ToolResult.ok(message="Copied text to clipboard", data={"written": text[:50]})

            current = pyperclip.paste()
            logger.info("Read clipboard contents")
            return ToolResult.ok(message="Read clipboard", data={"content": current})

        except Exception as e:
            msg = f"Failed to access clipboard: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register system tools."""
    tool_manager.register(ClipboardTool())

