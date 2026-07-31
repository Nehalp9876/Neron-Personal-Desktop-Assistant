"""Task planning and decomposition module."""

from typing import Any

from backend.llm.router import LLMRouter
from backend.logger import logger


class Planner:
    """Decomposes complex tasks into executable steps."""

    def __init__(self, llm_router: LLMRouter):
        self.llm_router = llm_router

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

        return f"""You are a task planning assistant. Given a user task, break it down into clear, 
executable steps. Each step should be specific and actionable.

User Task: {task}{context_str}

Respond with a JSON object:
{{
  "steps": [
    {{
      "id": "step_1",
      "action": "description of what to do",
      "tool": "tool_name",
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

