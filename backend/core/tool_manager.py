"""Tool registry and management system.

Responsible for:
    - registering tools
    - unregistering tools
    - executing tools
    - listing tools
    - exposing tool schemas in LLM-compatible format
"""

from typing import Any

from backend.core.tool import BaseTool, ToolMetadata
from backend.core.tool_result import ToolResult
from backend.core.exceptions import ToolExecutionError, ToolValidationError
from backend.logger import logger


class ToolManager:
    """Manages registration, retrieval, and execution of tools."""

    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    # ------------------------------------------------------------------
    # Registration
    # ------------------------------------------------------------------

    def register(self, tool: BaseTool) -> None:
        """Register a tool instance."""
        if not isinstance(tool, BaseTool):
            raise TypeError(f"Expected BaseTool instance, got {type(tool).__name__}")
        self._tools[tool.name] = tool
        logger.info(f"Registered tool: {tool.name}")

    def unregister(self, name: str) -> None:
        """Unregister a tool by name."""
        removed = self._tools.pop(name, None)
        if removed:
            logger.info(f"Unregistered tool: {name}")

    # ------------------------------------------------------------------
    # Retrieval
    # ------------------------------------------------------------------

    def get_tool(self, name: str) -> BaseTool | None:
        """Get a registered tool by name."""
        return self._tools.get(name)

    def list_tools(self) -> list[dict[str, str]]:
        """List all registered tools with basic metadata."""
        return [
            {"name": t.name, "description": t.description}
            for t in self._tools.values()
        ]

    def get_tool_schemas(self, format: str = "openai") -> list[dict[str, Any]]:
        """Return every tool's metadata in an LLM-compatible format.

        Args:
            format: "openai" or "anthropic" — controls the schema dialect.

        Returns:
            A list of tool definition dicts suitable for function/tool calling.
        """
        schemas: list[dict[str, Any]] = []
        for tool in self._tools.values():
            metadata: ToolMetadata = tool.get_metadata()
            if format == "anthropic":
                schemas.append(metadata.to_anthropic_schema())
            else:
                schemas.append(metadata.to_openai_schema())
        return schemas

    # ------------------------------------------------------------------
    # Execution
    # ------------------------------------------------------------------

    async def execute(self, tool_name: str, **params: Any) -> ToolResult:
        """Execute a registered tool with validated parameters.

        Args:
            tool_name: The unique name of the tool to execute.
            **params: Parameters to pass to the tool.

        Returns:
            A ToolResult instance — never a raw dict.

        Raises:
            ToolValidationError: If required parameters are missing.
        """
        tool = self._tools.get(tool_name)
        if tool is None:
            return ToolResult.fail(message=f"Tool '{tool_name}' not found")

        # Basic parameter validation & type coercion against schema
        for param in tool.parameters:
            if param.required and param.name not in params:
                raise ToolValidationError(
                    tool_name=tool_name,
                    field=param.name,
                    message=f"Required parameter '{param.name}' is missing",
                )
            if param.name in params and isinstance(params[param.name], str):
                try:
                    if param.type == "integer":
                        params[param.name] = int(params[param.name])
                    elif param.type == "number":
                        params[param.name] = float(params[param.name])
                    elif param.type == "boolean":
                        params[param.name] = params[param.name].lower() in ("true", "1", "yes")
                except ValueError:
                    pass

        try:
            result = await tool.execute(**params)
            if isinstance(result, ToolResult):
                return result
            # Defensive: if a plugin accidentally returns something else, wrap it
            logger.warning(
                f"Tool '{tool_name}' returned {type(result).__name__} instead of ToolResult — wrapping"
            )
            return ToolResult.ok(data={"raw": result})
        except ToolExecutionError:
            raise
        except Exception as exc:
            raise ToolExecutionError(
                tool_name=tool_name,
                message=str(exc),
                original=exc,
            ) from exc

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    @property
    def tool_count(self) -> int:
        """Return the number of registered tools."""
        return len(self._tools)
