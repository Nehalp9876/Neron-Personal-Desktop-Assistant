"""Task planning and decomposition module."""

from typing import Any

from backend.llm.router import LLMRouter
from backend.logger import logger


class Planner:
    """Decomposes complex tasks into executable steps."""

    def __init__(self, llm_router: LLMRouter, tool_manager: Any = None):
        self.llm_router = llm_router
        self.tool_manager = tool_manager

    async def create_plan(self, task: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        """Create a step-by-step plan for a given task."""
        logger.info(f"Creating plan for task: {task[:50]}...")

        prompt = self._build_planning_prompt(task, context)
        response = await self.llm_router.generate(prompt)

        plan = self._parse_plan(response)
        return plan

    def _build_planning_prompt(self, task: str, context: dict[str, Any] | None = None) -> str:
        context_str = ""
        if context:
            context_str = f"\nContext: {context}"

        schemas = self.tool_manager.get_tool_schemas() if self.tool_manager else []
        if schemas:
            lines = []
            for s in schemas:
                fn = s.get("function", {})
                name = fn.get("name", "")
                desc = fn.get("description", "")
                params_props = fn.get("parameters", {}).get("properties", {})
                required = set(fn.get("parameters", {}).get("required", []))
                param_list = ", ".join(
                    f"{p}{'*' if p in required else ''}" for p in params_props.keys()
                )
                lines.append(f"- {name}({param_list}): {desc}")
            tools_str = "\n".join(lines)
        else:
            tools_str = "None (no external tools registered; use tool='llm' to respond directly)"

        return f"""You are Neron, a helpful AI assistant and task planner.
Given a user task, break it down into executable steps using ONLY the available tools listed below.
If the user is just chatting (e.g. "hi", questions, or no registered tool applies), use "tool": "llm" and put your direct reply in "params": {{"response": "your reply"}}.

Available Tools:
{tools_str}

User Task: {task}{context_str}

Respond with a JSON object:
{{
  "steps": [
    {{
      "id": "step_1",
      "action": "description of what to do",
      "tool": "exact_tool_name_or_llm",
      "params": {{ "key": "value" }}
    }}
  ],
  "reasoning": "why this plan was chosen"
}}"""

    def _parse_plan(self, response: str) -> dict[str, Any]:
        """Parse LLM response into a structured plan."""
        import json
        import re

        try:
            # Extract JSON from response
            json_match = re.search(r"\{.*\}", response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return {"steps": [], "reasoning": "Failed to parse plan"}
        except (json.JSONDecodeError, AttributeError) as e:
            logger.error(f"Failed to parse plan: {e}")
            return {"steps": [{"id": "step_1", "action": response, "tool": "llm", "params": {}}], "reasoning": "Fallback plan"}

