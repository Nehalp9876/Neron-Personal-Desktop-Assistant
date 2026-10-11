# Neron API Documentation

## REST Endpoints

### Health Check

```
GET /health
```

Response:
```json
{ "status": "ok", "version": "1.0.0" }
```

### Process Task

```
POST /task
Content-Type: application/json

{
  "task": "Open Chrome and search for weather",
  "session_id": "session-123"
}
```

Response:
```json
{
  "plan": {
    "steps": [
      { "id": "1", "action": "open_app", "tool": "open_app", "params": { "name": "chrome" } }
    ],
    "reasoning": "The user wants to open Chrome..."
  },
  "results": [
    { "success": true, "message": "Chrome opened successfully" }
  ]
}
```

### List Tools

```
GET /tools
```

Response:
```json
{
  "tools": [
    { "name": "open_app", "description": "Open a desktop application" },
    { "name": "google_search", "description": "Search Google" }
  ]
}
```

### Session History

```
GET /sessions/{session_id}/history
```

### WebSocket

```
WebSocket: ws://localhost:8000/ws
```

Messages:
- `{"type": "task", "task": "..."}` — Submit a task
- `{"type": "plan", "plan": {...}}` — Plan generated
- `{"type": "result", "result": {...}}` — Step result
- `{"type": "error", "message": "..."}` — Error occurred

