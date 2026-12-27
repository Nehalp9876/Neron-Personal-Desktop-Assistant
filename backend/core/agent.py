"""Main agent orchestrator that coordinates planning, execution, and memory."""

from typing import Any

from backend.core.planner import Planner
from backend.core.executor import Executor
from backend.core.tool_manager import ToolManager
from backend.plugins.plugin_loader import PluginLoader
from backend.config import settings
from backend.core.event_bus import EventBus
from backend.core.session import SessionManager
from backend.core.context import ContextManager
from backend.llm.router import LLMRouter
from backend.memory.memory_manager import MemoryManager
from backend.logger import logger


class Agent:
    """Main Neron agent coordinating all subsystems."""

    def __init__(self):
        self.event_bus = EventBus()
        self.tool_manager = ToolManager()
        self.plugin_loader = PluginLoader(self.tool_manager)
        self.llm_router = LLMRouter()
        self.memory_manager = MemoryManager()
        self.planner = Planner(self.llm_router, self.tool_manager)
        self.executor = Executor(self.tool_manager, self.event_bus)
        self.session_manager = SessionManager()
        self.context_manager = ContextManager()
        self._running = False

    async def start(self):
        """Start the agent and all subsystems."""
        logger.info("Starting Neron agent...")
        self._running = True
        if settings.PLUGINS_ENABLED:
            await self.plugin_loader.load_all()
        await self.memory_manager.initialize()
        await self.event_bus.emit("agent:started")

    async def stop(self):
        """Gracefully stop the agent."""
        logger.info("Stopping Neron agent...")
        self._running = False
        await self.memory_manager.shutdown()
        await self.event_bus.emit("agent:stopped")

    async def process_task(self, task: str, session_id: str | None = None) -> dict[str, Any]:
        """Process a user task end-to-end."""
        session = self.session_manager.get_or_create(session_id)
        context = self.context_manager.build_context(session, task)

        # Plan
        plan = await self.planner.create_plan(task, context)
        await self.event_bus.emit("task:planned", {"task": task, "plan": plan})

        # Execute
        results = []
        for step in plan.get("steps", []):
            result = await self.executor.execute_step(step, context)
            results.append(result)
            await self.event_bus.emit(
                "step:completed",
                {"step": step, "result": result.to_dict()},
            )

        # Store in memory & session history for ongoing context
        serialised_results = [r.to_dict() if hasattr(r, "to_dict") else r for r in results]
        summary = "; ".join(
            r.get("message", "") for r in serialised_results if isinstance(r, dict) and r.get("message")
        )
        session.history.append({"user": task, "assistant": summary})
        await self.memory_manager.store_conversation(session.id, task, serialised_results)

        return {"plan": plan, "results": [r.to_dict() if hasattr(r, "to_dict") else r for r in results]}
