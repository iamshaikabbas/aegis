# Contributing to Aegis Platform

Thank you for helping build an open, self-hosted enterprise AI platform.
Contributions of code, documentation, tests, plugins, and bug reports are welcome.

---

## Development Setup

Requirements: Python 3.14+ and [uv](https://docs.astral.sh/uv/), plus
[Ollama](https://ollama.com/) for local model inference.

```bash
git clone https://github.com/iamshaikabbas/aegis.git
cd aegis
uv sync --group dev
cp config/.env.example config/.env   # fill in local values; never commit this file
ollama pull llama3.2:3b
uv run uvicorn apps.api.main:app --reload
```

The API is available at `http://127.0.0.1:8000` and interactive docs at
`http://127.0.0.1:8000/docs`.

With Docker Compose (starts the API and Ollama together):

```bash
docker compose up --build
```

---

## Checks Before Opening a Pull Request

```bash
uv run ruff check .
uv run pytest -q
uv run python -m compileall -q aegis apps packages plugins main.py
```

GitHub Actions runs the same checks plus a Docker build on pushes and pull
requests targeting `main`.

---

## Contribution Guidelines

- Keep core platform logic independent of AI providers and frameworks where
  practical (see `docs/architecture.md`).
- Add or update tests for behavior changes under `tests/`.
- Update relevant documentation in `docs/` and `CHANGELOG.md`.
- Never commit `config/.env`, API keys, passwords, `logs/`, or `storage/`.
  Only commit `config/.env.example` for new settings.
- Use clear, small commits with conventional prefixes such as `feat:`,
  `fix:`, `docs:`, `test:`, `chore:`, and `refactor:`.
- Fill in empty placeholder files rather than removing them when adding their
  content.

## Adding a Plugin

See [docs/PLUGIN_SDK.md](docs/PLUGIN_SDK.md) for the plugin interface and
registration steps.

## Reporting Issues

Open a GitHub issue with the steps to reproduce, expected behavior, actual
behavior, Python/OS versions, and relevant (redacted) log output. For
security vulnerabilities, follow [docs/SECURITY.md](docs/SECURITY.md) instead
of opening a public issue.

## Code of Conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
