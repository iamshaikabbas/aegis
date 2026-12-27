# Roadmap

Status: Draft — aligned with `README.md`, `docs/PRD.md`, and
`docs/architecture.md`.

Aegis Platform is currently **Pre-Alpha (0.1.0)**. The focus is a small, stable
core plus five well-built plugins before expanding scope.

---

## Phase 1 — Core Platform (in progress)

- [x] FastAPI application with health, chat, streaming, session chat, and
      models endpoints
- [x] Configuration loader and environment templates (`config/.env.example`)
- [x] Plugin manager, domain plugins, and understanding engine
- [x] Conversation and multi-session memory
- [x] Docker image, Docker Compose, CI, and test suite
- [ ] Complete kernel interfaces and `packages/` SDK scaffolding
- [ ] Authentication (JWT), role-based access control, and audit logging
- [ ] SQLite (dev) / PostgreSQL (prod) persistence layer
- [ ] Frontend web application (`apps/web`)

## Phase 2 — AI Gateway

- [x] Ollama chat and streaming provider
- [ ] LM Studio and vLLM providers
- [ ] Optional OpenAI / Gemini / Claude providers
- [ ] Runtime provider and model switching per request

## Phase 3 — Official Modules / V1 Plugins

- [x] Chat Assistant (domain prompt plugins and conversation memory)
- [ ] Document Intelligence (PDF / DOCX / PPTX / TXT ingestion and Q&A)
- [ ] Code Assistant (explain, debug, review, document, test)
- [ ] Cyber Assistant (log ingestion and anomaly analysis)
- [ ] DevOps Assistant (Dockerfile, Kubernetes, GitHub Actions, Terraform)
- [ ] Vector search with ChromaDB

## Phase 4 — Plugin SDK

- [ ] Stable `packages/plugin-sdk` API (`register()`, `add_agent()`,
      `add_routes()`, `add_ui()`)
- [ ] Plugin isolation and permission model
- [ ] Plugin lifecycle and versioning

## Phase 5 — Community Plugins

- [ ] External plugin installation and discovery
- [ ] Plugin marketplace / registry
- [ ] Contributor tooling and templates

## Phase 6 — Enterprise Features

- [ ] SSO, MFA, LDAP / Active Directory hooks
- [ ] Workspace and user management
- [ ] Enterprise dashboard and observability
- [ ] Multi-factor audit trail and governance policies

## Future Architecture

Multi-agent framework, workflow engine, voice and vision interfaces,
Kubernetes deployment, and distributed multi-node AI runtime (see
`docs/architecture.md`, Section 12).

---

## Success Criteria (6 Months)

Real teams deploy Aegis internally; external contributors submit plugins
without touching core code; CI passes with all five plugins functional
end-to-end; a new user reaches working AI chat in under five minutes.
