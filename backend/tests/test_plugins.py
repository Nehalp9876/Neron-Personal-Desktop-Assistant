"""Tests for plugin tools."""

import pytest

from backend.core.tool_manager import ToolManager
from backend.core.tool_result import ToolResult
from backend.plugins.files.read import ReadFileTool


@pytest.fixture
def tool_manager():
    mgr = ToolManager()
    return mgr


def test_tool_manager_initialization(tool_manager):
    assert len(tool_manager.list_tools()) == 0


def test_read_file_tool_parameters():
    tool = ReadFileTool()
    assert tool.name == "read_file"
    assert len(tool.parameters) > 0


@pytest.mark.asyncio
async def test_read_nonexistent_file():
    tool = ReadFileTool()
    result = await tool.execute(path="/nonexistent/path.txt")
    assert isinstance(result, ToolResult)
    assert not result.success

