"""Google Search plugin for browser automation."""

import webbrowser
from urllib.parse import quote_plus

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class GoogleSearchTool(BaseTool):
    """Tool for performing a Google search in the browser."""

    name = "google_search"
    description = "Open a Google search in the default browser for a given query"

    parameters = [
        ToolParameter(
            name="query",
            type="string",
            description="The search query to perform",
            required=True,
        ),
    ]

    async def execute(self, query: str, **kwargs) -> ToolResult:
        """Perform a Google search."""
        try:
            search_url = f"https://www.google.com/search?q={quote_plus(query)}"
            webbrowser.open(search_url)
            logger.info(f"Opened Google search for: {query}")
            return ToolResult.ok(
                message=f"Opened Google search for '{query}'",
                data={"query": query, "url": search_url},
            )
        except Exception as e:
            msg = f"Failed to open Google search: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register Google tools."""
    tool_manager.register(GoogleSearchTool())

