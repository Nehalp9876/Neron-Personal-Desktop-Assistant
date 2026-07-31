"""Step executor that runs planned actions using tools."""

from typing import Any

from backend.core.tool_manager import ToolManager
from backend.core.event_bus import EventBus
from backend.logger import logger


class Executor:
    """Executes individual plan steps using registered tools."""

    def __init__(self, tool_manager: ToolManager, event_bus: EventBus):
        self.tool_manager = tool_manager
        self.event_bus = event_bus

    async def execute_step(self, step: dict[str, Any], context: dict[str, Any] | None = None) -> dict[str, Any]:
        """Execute a single plan step."""
        tool_name = step.get("tool", "")
        params = step.get("params", {})

        logger.info(f"Executing step {step.get('id')}: {step.get('action', '')}")

        tool = self.tool_manager.get_tool(tool_name)
        if not tool:
            return {"success": False, "error": f"Tool '{tool_name}' not found"}

        try:
            result = await tool.execute(**params)
            await self.event_bus.emit("tool:executed", {"tool": tool_name, "result": result})
            return {"success": True, "result": result}
        except Exception as e:
            logger.error(f"Step execution failed: {e}")
            return {"success": False, "error": str(e)}

