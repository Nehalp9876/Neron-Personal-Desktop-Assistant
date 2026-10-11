"""ChatGPT plugin for browser automation."""

import webbrowser
from urllib.parse import quote_plus

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class ChatGPTTool(BaseTool):
    """Tool for opening ChatGPT with an optional prompt."""

    name = "chatgpt"
    description = "Open ChatGPT in the browser, optionally with a prompt"

    parameters = [
        ToolParameter(
            name="prompt",
            type="string",
            description="Optional prompt to pre-fill in ChatGPT",
            required=False,
            default="",
        ),
    ]

    async def execute(self, prompt: str = "", **kwargs) -> ToolResult:
        """Open ChatGPT, optionally with a pre-filled prompt."""
        try:
            if prompt:
                # Use ChatGPT's share link format for pre-filling
                url = f"https://chatgpt.com/?q={quote_plus(prompt)}"
            else:
                url = "https://chatgpt.com"
            webbrowser.open(url)
            logger.info(f"Opened ChatGPT with prompt: {prompt[:50]}...")
            return ToolResult.ok(
                message="Opened ChatGPT",
                data={"url": url, "has_prompt": bool(prompt)},
            )
        except Exception as e:
            msg = f"Failed to open ChatGPT: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register ChatGPT tools."""
    tool_manager.register(ChatGPTTool())

