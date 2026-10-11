"""YouTube plugin for browser automation."""

import webbrowser
from urllib.parse import quote_plus

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class YouTubeTool(BaseTool):
    """Tool for searching or opening videos on YouTube."""

    name = "youtube"
    description = "Open YouTube search results or a specific video URL"

    parameters = [
        ToolParameter(
            name="query",
            type="string",
            description="Search query or full YouTube URL",
            required=True,
        ),
    ]

    async def execute(self, query: str, **kwargs) -> ToolResult:
        """Open YouTube with a search or direct URL."""
        try:
            if query.startswith("http"):
                url = query
                mode = "direct"
            else:
                url = f"https://www.youtube.com/results?search_query={quote_plus(query)}"
                mode = "search"
            webbrowser.open(url)
            logger.info(f"Opened YouTube ({mode}): {query}")
            return ToolResult.ok(
                message=f"Opened YouTube: {query}",
                data={"query": query, "url": url, "mode": mode},
            )
        except Exception as e:
            msg = f"Failed to open YouTube: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register YouTube tools."""
    tool_manager.register(YouTubeTool())

