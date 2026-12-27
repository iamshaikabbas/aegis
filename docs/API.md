# Aegis Platform API

Base URL: `http://127.0.0.1:8000`

The backend is built with FastAPI. Interactive OpenAPI documentation is served
at `/docs` and the schema at `/openapi.json`.

Authentication, RBAC, and rate limiting are **planned** and not yet enforced in
this pre-alpha release. Do not expose the API directly to untrusted networks.

---

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Service name, status, and version |
| `GET` | `/health` | Health check |
| `GET` | `/api/v1/models` | Default provider and registered provider names |
| `POST` | `/api/v1/chat` | Single-turn chat using conversation memory |
| `POST` | `/api/v1/stream` | Streaming plain-text chat response |
| `POST` | `/api/v1/session/chat` | Multi-session chat |

---

## `GET /`

```json
{
  "name": "Aegis Platform",
  "status": "running",
  "version": "0.1.0"
}
```

## `GET /health`

```json
{
  "status": "healthy",
  "service": "aegis",
  "version": "0.1.0"
}
```

## `GET /api/v1/models`

Returns the configured default provider and the list of registered AI
providers.

```json
{
  "default": "ollama",
  "providers": ["ollama"]
}
```

## `POST /api/v1/chat`

Request body (`ChatRequest`):

```json
{
  "message": "Explain normalization in the understanding engine",
  "provider": "ollama"
}
```

`provider` is optional and defaults to `ollama`.

Response:

```json
{
  "provider": "ollama",
  "memory_size": 1,
  "response": "..."
}
```

The message is analyzed by the understanding engine, routed to a domain plugin
via `plugin_manager.resolve()`, turned into a prompt, and sent to the selected
AI provider.

## `POST /api/v1/stream`

Request body (`StreamRequest`):

```json
{
  "message": "Explain transformers",
  "provider": "ollama"
}
```

Response: `text/plain` stream of response chunks from
`ai_manager.stream_chat()`.

## `POST /api/v1/session/chat`

Request body (`SessionChatRequest`):

```json
{
  "session_id": "my-session",
  "message": "Hello",
  "provider": "ollama"
}
```

Response:

```json
{
  "session": "my-session",
  "provider": "ollama",
  "messages": 1,
  "response": "..."
}
```

Conversation history is kept per `session_id` by `session_manager`.

---

## Errors

Standard FastAPI validation errors (HTTP 422) are returned for malformed
request bodies. Provider connection failures propagate from the Ollama runtime;
ensure Ollama is running at `OLLAMA_HOST` (default `http://localhost:11434`)
and that the configured model is pulled.

See [CONTRIBUTING.md](../CONTRIBUTING.md) for running the API locally and
[SECURITY.md](SECURITY.md) before deploying it.
