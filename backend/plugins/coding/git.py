"""Git operations plugin."""

import asyncio
import subprocess
from typing import Any

from backend.core.tool import BaseTool, ToolParameter
from backend.core.tool_result import ToolResult
from backend.core.tool_manager import ToolManager
from backend.logger import logger


class GitTool(BaseTool):
    """Tool for running git commands in a repository."""

    name = "git"
    description = "Run a git command in a specified repository directory"

    parameters = [
        ToolParameter(
            name="repo_path",
            type="string",
            description="Path to the git repository",
            required=True,
        ),
        ToolParameter(
            name="command",
            type="string",
            description="Git command to run (without the 'git' prefix)",
            required=True,
        ),
    ]

    async def execute(self, repo_path: str, command: str, **kwargs) -> ToolResult:
        """Run a git command."""
        try:
            # Split command string safely
            parts = command.split()
            cmd = ["git"] + parts
            logger.info(f"Running git {command} in {repo_path}")

            process = await asyncio.create_subprocess_exec(
                *cmd,
                cwd=repo_path,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=60)

            output = stdout.decode(errors="replace")
            error = stderr.decode(errors="replace")
            success = process.returncode == 0

            return ToolResult(
                success=success,
                message=f"Git {command.split()[0]} completed" if success else f"Git command failed (exit {process.returncode})",
                data={"stdout": output, "stderr": error, "exit_code": process.returncode},
            )
        except asyncio.TimeoutError:
            msg = "Git command timed out after 60s"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except FileNotFoundError:
            msg = "Git not found in PATH"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=msg)
        except Exception as e:
            msg = f"Failed to run git command: {e}"
            logger.error(msg)
            return ToolResult.fail(message=msg, error=str(e))


async def register_tools(tool_manager: ToolManager) -> None:
    """Register coding tools."""
    tool_manager.register(GitTool())

