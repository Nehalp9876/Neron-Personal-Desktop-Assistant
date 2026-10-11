"""GitHub plugin for browser automation."""

import webbrowser
from urllib.parse import quote_plus

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class GitHubTool(BaseTool):
    """Tool for opening GitHub repositories or searching."""

    name = "github"
    description = "Open a GitHub repository, profile, or search results"

    parameters = [
        ToolParameter(
            name="query",
            type="string",
            description="Repository path (e.g. 'owner/repo'), username, or search term",
            required=True,
        ),
    ]

    async def execute(self, query: str, **kwargs) -> ToolResult:
        """Open GitHub with a path or search."""
        try:
            # Try direct navigation first (owner/repo or username)
            if "/" in query or query.endswith(".com"):
                url = query if query.startswith("http") else f"https://github.com/{query}"
            else:
                url = f"https://github.com/search?q={quote_plus(query)}&type=repositories"
            webbrowser.open(url)
            logger.info(f"Opened GitHub: {query}")
            return ToolResult.ok(
                message=f"Opened GitHub: {query}",
                data={"query": query, "url": url},
            )
        except Exception as e:
            msg = f"Failed to open GitHub: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register GitHub tools."""
    tool_manager.register(GitHubTool())

