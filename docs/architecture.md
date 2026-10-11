# Neron Architecture

## Overview

Neron is built on a modular, event-driven architecture with three main layers:

- **Backend (Python/FastAPI)** — Core AI agent, LLM integrations, plugin system, memory
- **Frontend (React/TypeScript/Electron)** — User interface with chat, settings, memory views
- **Communication** — REST API + WebSocket for real-time bidirectional communication

## Backend Architecture

```
┌─────────────────────────────────────┐
│           Fast API Server           │
│  ┌───────────┐  ┌────────────────┐  │
│  │   Routes   │  │   WebSocket   │  │
│  └─────┬─────┘  └──────┬─────────┘  │
│        │               │            │
│  ┌─────┴───────────────┴──────┐     │
│  │          Agent             │     │
│  │  ┌──────────┐ ┌────────┐  │     │
│  │  │  Planner  │ │Executor│  │     │
│  │  └──────────┘ └────┬───┘  │     │
│  │  ┌──────────┐ ┌────┴────┐ │     │
│  │  │ToolMgr   │ │EventBus │ │     │
│  │  └──────────┘ └─────────┘ │     │
│  └────────────┬──────────────┘     │
│               │                    │
│  ┌────────────┴──────────────┐     │
│  │        Plugins            │     │
│  │  Apps Browser Files ...   │     │
│  └───────────────────────────┘     │
│  ┌──────────┐ ┌────────────────┐  │
│  │   LLM    │ │    Memory     │   │
│  │ Router   │ │   Manager     │   │
│  └──────────┘ └────────────────┘  │
└─────────────────────────────────────┘
```

### Core Components

1. **Agent** — Central orchestrator; receives tasks, invokes planner, delegates execution
2. **Planner** — Uses LLM to break tasks into executable steps
3. **Executor** — Runs planned steps through the tool manager
4. **Tool Manager** — Registers and dispatches tool calls to plugins
5. **Event Bus** — Pub/sub for internal events (logging, metrics, notifications)
6. **Session Manager** — Manages conversation sessions and state

### LLM Layer

Supports multiple providers through a common interface:
- **Gemini** (Google)
- **OpenRouter** (Multi-provider gateway)
- **Groq** (High-speed inference)

The LLM Router selects the active provider based on configuration.

### Plugin System

Plugins are self-contained modules that register tools with the Tool Manager. Categories:

| Category   | Tools                                      |
|------------|--------------------------------------------|
| Apps       | open_app, close_app, switch_app            |
| Browser    | browser_navigate, google_search, youtube   |
| Files      | create, delete, rename, search, move, read |
| System     | volume, brightness, screenshot, clipboard  |
| Terminal   | run_command                                |
| Coding     | open_vscode, git, run_python               |

### Memory System

- **SQLite Store** — Persistent chat history and context
- **Vector Store** (ChromaDB) — Semantic search over past interactions
- **Embeddings** (sentence-transformers) — Generate vector embeddings
- **Profile** — User preferences and settings

### Voice & Vision

- **Speech-to-Text** — Microphone capture + Whisper/Web Speech API
- **Text-to-Speech** — Edge TTS / pyttsx3
- **Wake Word** — Silero VAD for voice activation
- **Vision** — Screenshot capture, OCR (Tesseract), screen analysis

