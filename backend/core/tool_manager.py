"""Tool registry and management system."""

from typing import Any
from backend.logger import logger


class BaseTool:
    """Base class for all tools."""

    name: str = ""
    description: str = ""

    async def execute(self, **kwargs) -> Any:
        raise NotImplementedError


class ToolManager:
    """Manages registration and retrieval of tools."""

    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool):
        """Register a tool instance."""
        self._tools[tool.name] = tool
        logger.info(f"Registered tool: {tool.name}")

    def unregister(self, name: str):
        """Unregister a tool by name."""
        self._tools.pop(name, None)
        logger.info(f"Unregistered tool: {name}")

    def get_tool(self, name: str) -> BaseTool | None:
        """Get a registered tool by name."""
        return self._tools.get(name)

    def list_tools(self) -> list[dict[str, str]]:
        """List all registered tools with metadata."""
        return [
            {"name": t.name, "description": t.description}
            for t in self._tools.values()
        ]

    async def load_plugins(self, plugin_dir: str):
        """Dynamically load tools from plugin directory."""
        import importlib
        import pkgutil
        import os

        for entry in os.listdir(plugin_dir):
            plugin_path = os.path.join(plugin_dir, entry)
            if os.path.isdir(plugin_path) and not entry.startswith("_"):
                try:
                    module = importlib.import_module(f"backend.plugins.{entry}")
                    if hasattr(module, "register_tools"):
                        await module.register_tools(self)
                except ImportError as e:
                    logger.warning(f"Could not load plugin {entry}: {e}")

