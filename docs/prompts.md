# Neron Prompting Guide

## System Prompt

The system prompt defines Neron's core behavior:

```
You are Neron, an intelligent desktop AI assistant.
You can control applications, browse the web, manage files,
adjust system settings, run commands, and execute code.

When given a task:
1. Break it down into logical steps
2. Use the available tools to execute each step
3. Report results clearly
4. Ask for clarification if needed

Be concise, helpful, and proactive.
```

## Task Planning Prompt

When planning tasks, the LLM receives:

```
Available tools:
{tool_descriptions}

User task: {task}

Break this task into executable steps. For each step, specify:
- action: what to do
- tool: which tool to use
- params: parameters for the tool
- reasoning: why this step is needed

Return a JSON plan with steps array and overall reasoning.
```

## Best Practices

1. **Be specific** — "Open Chrome and go to google.com" works better than "Browse the web"
2. **One task at a time** — Complex workflows can be chained
3. **Provide context** — "Search for Python tutorials" is better than "Search"
4. **Use natural language** — Neron understands conversational commands

