# Changelog

All notable changes to Aegis Platform are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Plugin manager (`aegis/plugins/manager.py`) with registration, task-based
  resolution, general fallback, and lifecycle hooks.
- Docker image (`Dockerfile`, `.dockerignore`) and `docker-compose.yml` with an
  Ollama service.
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) running ruff,
  compile checks, pytest, and a Docker build.
- Test suite under `tests/` covering the plugin manager, understanding engine,
  and FastAPI endpoints.
- Project documentation: API, Plugin SDK, Security, Contributing, Contributors,
  Code of Conduct, Roadmap, and Apache 2.0 License.

### Changed
- Fixed the unused re-export in `aegis/models/__init__.py`.
- Wired plugin initialize/shutdown hooks into application startup and shutdown.
- Fixed session chat provider arguments and enabled conversation history in
  `OllamaProvider` and `AIProvider`.
- Recorded chat turns in `conversation_memory` so `memory_size` is accurate.

---

## [0.1.0] - Pre-Alpha

Initial platform foundation.

### Added
- FastAPI backend application (`apps/api`) with health, chat, streaming,
  session chat, and models endpoints.
- Understanding engine (`aegis/engine/understanding`) with normalization,
  entity extraction, intent/task analysis, and routing decisions.
- Teaching engine (`aegis/engine/teaching`) scaffolds.
- Domain plugins: general, programming, leetcode, ai, math, and ece.
- Ollama AI provider with chat and streaming responses.
- Conversation and multi-session memory (`aegis/memory`).
- Configuration service, container, kernel lifecycle, provider registry,
  and plugin contracts.
- Architecture and Product Requirements documents (`docs/architecture.md`,
  `docs/PRD.md`) and `README.md`.

### Known Limitations
- Authentication, RBAC, audit logging, frontend UI, and additional AI
  providers are planned but not yet implemented.
- Requires a local Ollama runtime with a pulled model for chat responses.

[Unreleased]: https://github.com/iamshaikabbas/aegis/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/iamshaikabbas/aegis/releases/tag/v0.1.0
