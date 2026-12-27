"""Step executor that runs planned actions using tools."""

from typing import Any

from backend.core.tool_manager import ToolManager
from backend.core.tool_result import ToolResult
from backend.core.event_bus import EventBus
from backend.core.exceptions import ToolExecutionError, ToolValidationError
from backend.logger import logger


class Executor:
    """Executes individual plan steps using registered tools."""

    def __init__(self, tool_manager: ToolManager, event_bus: EventBus):
        self.tool_manager = tool_manager
        self.event_bus = event_bus

    async def execute_step(
        self, step: dict[str, Any], context: dict[str, Any] | None = None
    ) -> ToolResult:
        """Execute a single plan step.

        Args:
            step: A dict with keys "tool", "params", and optionally "id"/"action".
            context: Optional shared context from the planner (currently unused).

        Returns:
            A ToolResult instance — never a raw dict.
        """
        tool_name = step.get("tool", "")
        params = step.get("params", {})

        logger.info(f"Executing step {step.get('id')}: {step.get('action', '')}")

        if not tool_name or tool_name == "llm":
            reply = params.get("response") or step.get("action", "")
            result = ToolResult.ok(message=reply)
            await self.event_bus.emit(
                "tool:executed",
                {"tool": "llm", "result": result.to_dict()},
            )
            return result

        try:
            result: ToolResult = await self.tool_manager.execute(tool_name, **params)
            await self.event_bus.emit(
                "tool:executed",
                {"tool": tool_name, "result": result.to_dict()},
            )
            return result
        except ToolValidationError as exc:
            logger.error(f"Step validation failed: {exc}")
            return ToolResult.fail(message=str(exc))
        except ToolExecutionError as exc:
            logger.error(f"Step execution failed: {exc}")
            return ToolResult.fail(message=str(exc))
