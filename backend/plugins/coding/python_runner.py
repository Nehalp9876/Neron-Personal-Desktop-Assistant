"""Python code execution plugin."""

import asyncio
import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class PythonRunnerTool(BaseTool):
    """Tool for executing Python code snippets."""

    name = "run_python"
    description = "Execute a Python code snippet and return its output"

    parameters = [
        ToolParameter(
            name="code",
            type="string",
            description="Python code to execute",
            required=True,
        ),
        ToolParameter(
            name="timeout",
            type="integer",
            description="Timeout in seconds (default 30)",
            required=False,
            default=30,
        ),
    ]

    async def execute(self, code: str, timeout: int = 30, **kwargs) -> ToolResult:
        """Run Python code."""
        try:
            logger.info("Running Python snippet...")
            process = await asyncio.create_subprocess_exec(
                "python", "-c", code,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            try:
                stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=timeout)
            except asyncio.TimeoutError:
                process.kill()
                return ToolResult.fail(message=f"Python execution timed out after {timeout}s")

            output = stdout.decode(errors="replace")
            error = stderr.decode(errors="replace")
            success = process.returncode == 0

            return ToolResult(
                success=success,
                message="Python code executed" if success else f"Python error (exit {process.returncode})",
                data={"stdout": output, "stderr": error, "exit_code": process.returncode},
            )
        except FileNotFoundError:
            msg = "Python not found in PATH"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to run Python: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register coding tools."""
    tool_manager.register(PythonRunnerTool())

