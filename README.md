# Aegis Platform

> **Open Enterprise AI Platform**
>
> Run AI on your infrastructure. Own your data. Extend everything.

---

## Vision

Aegis Platform is an open-source, self-hosted platform for building and running intelligent enterprise applications using local or cloud AI models.

Unlike traditional AI applications that rely on a single provider, Aegis provides a modular architecture where organizations can choose their own AI models, keep data private, and extend the platform through official modules and community plugins.

---

## Why Aegis?

Modern AI adoption faces several challenges:

- High recurring AI subscription costs
- Vendor lock-in
- Privacy concerns
- Fragmented AI tools
- Lack of extensibility

Aegis solves these problems by providing a secure, modular, self-hosted platform.

---

## Core Principles

- 🔒 Privacy First
- 🖥 Local First
- 🔌 Plugin First
- 🤖 AI Provider Agnostic
- 🌍 Open Source
- 🏢 Enterprise Ready

---

## Official Modules

Version 1 includes:

- Chat Assistant
- Document Intelligence
- Code Assistant
- DevOps Assistant
- Cybersecurity Assistant

---

## Technology Stack

### Frontend

- Next.js
- Tailwind CSS
- TypeScript

### Backend

- FastAPI

### AI

- Ollama
- LangGraph
- LangChain

### Databases

- PostgreSQL
- ChromaDB

### DevOps

- Docker
- Docker Compose
- GitHub Actions

---

## Project Status

Current Version

```
Pre-Alpha
```

The project is under active development.

---

## Quick Start

Requirements: Python 3.14+, [uv](https://docs.astral.sh/uv/), and
[Ollama](https://ollama.com/).

```bash
git clone https://github.com/iamshaikabbas/aegis.git
cd aegis
uv sync --group dev
cp config/.env.example config/.env   # fill in local values; never commit config/.env
ollama pull llama3.2:3b
uv run uvicorn apps.api.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive API docs, or run
`docker compose up --build` to start the API and Ollama together.

See [CONTRIBUTING.md](CONTRIBUTING.md) for checks and development workflow,
[docs/API.md](docs/API.md) for endpoints, and [docs/SECURITY.md](docs/SECURITY.md)
before deploying.

---

## Architecture

```
Frontend
     │
     ▼
FastAPI API
     │
     ▼
Core Platform
     │
 ┌───┼──────────┐
 ▼   ▼          ▼
Modules Plugins AI Gateway
                │
                ▼
             AI Models
```

---

## Roadmap

- Phase 1 — Core Platform
- Phase 2 — AI Gateway
- Phase 3 — Official Modules
- Phase 4 — Plugin SDK
- Phase 5 — Community Plugins
- Phase 6 — Enterprise Features

---

## Contributing

Aegis is community-driven.

Contributions are welcome.

See `CONTRIBUTING.md`.

---

## License

Apache License 2.0

---

**Build AI. Own Your Infrastructure.**