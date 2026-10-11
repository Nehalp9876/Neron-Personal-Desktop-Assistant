"""Abstract base tool and metadata definitions for the plugin system."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolParameter:
    """Describes a single parameter accepted by a tool."""

    name: str
    type: str  # "string", "integer", "boolean", "number", "array", "object"
    description: str
    required: bool = False
    default: Any = None
    enum: list[str] | None = None


@dataclass
class ToolMetadata:
    """Structured metadata describing a tool for LLM function calling."""

    name: str
    description: str
    parameters: list[ToolParameter] = field(default_factory=list)

    def to_openai_schema(self) -> dict:
        """Convert to OpenAI-compatible function calling schema."""
        properties = {}
        required_params = []

        for param in self.parameters:
            json_type = param.type
            prop: dict[str, Any] = {"type": json_type, "description": param.description}

            if param.enum:
                prop["enum"] = param.enum

            if param.default is not None:
                prop["default"] = param.default

            properties[param.name] = prop

            if param.required:
                required_params.append(param.name)

        schema: dict[str, Any] = {"type": "object", "properties": properties}
        if required_params:
            schema["required"] = required_params

        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": schema,
            },
        }

    def to_anthropic_schema(self) -> dict:
        """Convert to Anthropic-compatible tool schema."""
        properties = {}
        required_params = []

        for param in self.parameters:
            json_type = param.type
            prop: dict[str, Any] = {"type": json_type, "description": param.description}

            if param.enum:
                prop["enum"] = param.enum

            properties[param.name] = prop

            if param.required:
                required_params.append(param.name)

        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": properties,
                "required": required_params,
            },
        }


class BaseTool(ABC):
    """Abstract base class for all tools in the plugin system.

    Every tool must define:
        - name: unique identifier
        - description: what the tool does
        - parameters: list of ToolParameter for schema generation
        - execute(): the actual implementation
    """

    name: str = ""
    description: str = ""
    parameters: list[ToolParameter] = []

    def get_metadata(self) -> ToolMetadata:
        """Return structured metadata about this tool."""
        return ToolMetadata(
            name=self.name,
            description=self.description,
            parameters=self.parameters,
        )

    @abstractmethod
    async def execute(self, **kwargs: Any) -> Any:
        """Execute the tool with the given parameters.

        Must return a ToolResult instance.
        """
        ...
