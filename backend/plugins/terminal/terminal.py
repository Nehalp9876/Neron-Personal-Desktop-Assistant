"""Terminal command execution plugin."""

import asyncio
import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class TerminalTool(BaseTool):
    """Tool for running terminal commands safely."""

    name = "run_command"
    description = "Run a terminal command and return its output"

    parameters = [
        ToolParameter(
            name="command",
            type="string",
            description="The command to execute",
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

    async def execute(self, command: str, timeout: int = 30, **kwargs) -> ToolResult:
        """Run a command in the shell."""
        # Security: reject dangerous commands
        dangerous = ["rm -rf /", "format ", "del /f /s", "shutdown"]
        for d in dangerous:
            if d.lower() in command.lower():
                return ToolResult.fail(message=f"Command blocked (contains '{d}')")

        try:
            logger.info(f"Running command: {command[:80]}...")
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            try:
                stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=timeout)
            except asyncio.TimeoutError:
                process.kill()
                return ToolResult.fail(message=f"Command timed out after {timeout}s")

            output = stdout.decode(errors="replace")
            error = stderr.decode(errors="replace")
            success = process.returncode == 0

            logger.info(f"Command finished with exit code {process.returncode}")
            return ToolResult(
                success=success,
                message="Command executed" if success else f"Command failed (exit {process.returncode})",
                data={"stdout": output, "stderr": error, "exit_code": process.returncode},
            )
        except Exception as e:
            msg = f"Failed to run command: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register terminal tools."""
    tool_manager.register(TerminalTool())

