"""Browser automation plugin using webbrowser module."""

import webbrowser

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class OpenBrowserTool(BaseTool):
    """Tool for opening the default web browser."""

    name = "open_browser"
    description = "Open the default web browser, optionally to a specific URL"

    parameters = [
        ToolParameter(
            name="url",
            type="string",
            description="URL to open (defaults to a new tab)",
            required=False,
            default="",
        ),
    ]

    async def execute(self, url: str = "", **kwargs) -> ToolResult:
        """Open the browser, optionally navigating to a URL."""
        try:
            if url:
                webbrowser.open(url)
                logger.info(f"Opened browser at: {url}")
                return ToolResult.ok(
                    message=f"Opened browser at {url}",
                    data={"url": url},
                )
            webbrowser.open_new_tab("about:blank")
            logger.info("Opened browser (new tab)")
            return ToolResult.ok(message="Opened browser in a new tab")
        except Exception as e:
            msg = f"Failed to open browser: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register browser tools."""
    tool_manager.register(OpenBrowserTool())

