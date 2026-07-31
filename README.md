# Neron - AI Desktop Assistant

Neron is an intelligent, voice-enabled AI desktop assistant that can understand, plan, and execute complex tasks across your computer. It combines Large Language Models (LLMs) with a modular plugin system to interact with your applications, files, browser, and system settings.

## Features

- **Voice Interaction** - Natural speech-to-text and text-to-speech communication
- **Task Planning & Execution** - Intelligent task decomposition and execution
- **Plugin System** - Extensible architecture for adding new capabilities
- **Memory & Context** - Persistent memory with vector embeddings for long-term context
- **Vision Capabilities** - Screen analysis, OCR, and screenshot capture
- **Multi-LLM Support** - Gemini, OpenRouter, Groq, and more
- **Desktop Integration** - Control apps, files, system settings, and more
- **Modern UI** - Built with React + TypeScript + Electron

## Architecture

```
neron/
├── backend/          # Python FastAPI backend
│   ├── core/        # Agent core (planner, executor, event bus)
│   ├── llm/         # LLM integrations (Gemini, OpenRouter, Groq)
│   ├── memory/      # Memory management (SQLite, Vector DB)
│   ├── voice/       # Speech-to-text, text-to-speech
│   ├── vision/      # Screen analysis, OCR
│   ├── plugins/     # Modular plugin system
│   └── api/         # REST & WebSocket APIs
├── frontend/        # Electron + React UI
│   ├── electron/    # Electron main process
│   └── src/         # React app (pages, components, hooks)
├── docs/            # Documentation
└── scripts/         # Utility scripts
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Git

### Installation

1. Clone the repository
2. Run the installation script:
   ```bash
   # Windows
   .\scripts\install.ps1
   ```
3. Configure your environment:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```
4. Start the backend:
   ```bash
   .\scripts\run_backend.bat
   ```
5. Start the frontend (in a new terminal):
   ```bash
   .\scripts\run_frontend.bat
   ```

## License

MIT
