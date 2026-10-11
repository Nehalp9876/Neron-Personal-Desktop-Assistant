"""Core exceptions for the Neron agent framework."""


class ToolExecutionError(Exception):
    """Raised when a tool fails during execution."""

    def __init__(self, tool_name: str, message: str, original: Exception | None = None):
        self.tool_name = tool_name
        self.original = original
        super().__init__(f"[{tool_name}] {message}")


class ToolValidationError(Exception):
    """Raised when tool parameters fail validation."""

    def __init__(self, tool_name: str, field: str, message: str):
        self.tool_name = tool_name
        self.field = field
        super().__init__(f"[{tool_name}] Invalid parameter '{field}': {message}")


class PluginNotFoundError(Exception):
    """Raised when a plugin module cannot be found or loaded."""

    def __init__(self, plugin_name: str, message: str = ""):
        self.plugin_name = plugin_name
        super().__init__(f"Plugin '{plugin_name}' not found. {message}")
