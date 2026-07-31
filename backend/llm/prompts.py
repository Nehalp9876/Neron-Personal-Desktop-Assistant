"""Prompt templates for LLM interactions."""


SYSTEM_PROMPT = """You are Neron, an intelligent AI desktop assistant. You can:
- Understand and execute complex tasks on the user's computer
- Control applications, files, browser, and system settings
- Remember context from previous conversations
- Process voice commands and respond verbally
- Analyze screen content and images

Keep responses concise, helpful, and action-oriented.
"""

TASK_PLANNING_PROMPT = """Given a user task, break it down into executable steps.
Each step should specify which tool to use and what parameters to pass.

Available tools: {tools}

Task: {task}

Respond with a JSON plan:
{{
  "steps": [
    {{
      "id": "step_1",
      "action": "description",
      "tool": "tool_name",
      "params": {{}}
    }}
  ],
  "reasoning": "explanation"
}}
"""

SUMMARIZATION_PROMPT = """Summarize the following conversation history concisively, 
preserving key facts, decisions, and context that would be useful for future interactions:

{history}

Summary:"""
