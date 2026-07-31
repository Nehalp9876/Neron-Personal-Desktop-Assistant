"""Dynamic plugin loader that discovers and registers plugins."""

import importlib
import pkgutil
from pathlib import Path
from typing import Any

from backend.core.tool_manager import ToolManager
from backend.logger import logger


class PluginLoader:
    """Discovers and loads plugins from the plugins directory."""

    def __init__(self, tool_manager: ToolManager):
        self.tool_manager = tool_manager
        self._loaded_plugins: dict[str, Any] = {}

    async def load_all(self):
        """Load all available plugins."""
        plugin_packages = [
            "backend.plugins.apps",
            "backend.plugins.browser",
            "backend.plugins.files",
            "backend.plugins.system",
            "backend.plugins.terminal",
            "backend.plugins.coding",
        ]
        for package_name in plugin_packages:
            await self._load_plugin_package(package_name)
        logger.info(f"Loaded {len(self._loaded_plugins)} plugin packages")

    async def _load_plugin_package(self, package_name: str):
        """Load all modules in a plugin package."""
        try:
            package = importlib.import_module(package_name)
            for importer, modname, ispkg in pkgutil.walk_packages(
                package.__path__, package.__name__ + "."
            ):
                if not ispkg:
                    try:
                        module = importlib.import_module(modname)
                        if hasattr(module, "register_tools"):
                            tools = await module.register_tools(self.tool_manager)
                            self._loaded_plugins[modname] = tools
                            logger.info(f"Loaded plugin: {modname}")
                    except Exception as e:
                        logger.warning(f"Failed to load plugin {modname}: {e}")
        except ImportError as e:
            logger.warning(f"Could not load plugin package {package_name}: {e}")
