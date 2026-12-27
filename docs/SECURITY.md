# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| 0.1.x (Pre-Alpha) | Security fixes on best-effort basis |
| < 0.1.0 | Not supported |

Aegis is pre-alpha. It is not yet suitable for internet-facing or
multi-tenant production deployments.

## Reporting a Vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Report privately using GitHub's private vulnerability reporting on this
repository, or contact the maintainers directly via the email associated with
`iamshaikabbas` on GitHub. Include:

- Affected version or commit
- Description and potential impact
- Steps to reproduce (and a minimal proof of concept if available)
- Suggested mitigation, if known

You will receive an acknowledgement once the report is triaged. Please give
maintainers reasonable time to investigate and release a fix before public
disclosure.

## Secrets and Configuration

- `config/.env` is **ignored** by git and must never be committed. Use
  `config/.env.example` as the template and fill in local values privately.
- If an API key, password, or token is ever committed or shared, **rotate it
  immediately** at the issuing provider; removing it from the current commit
  does not invalidate it.
- Never put real credentials in YAML config files, tests, docs, or logs.
- `logs/` and `storage/` are ignored runtime directories and are excluded from
  Docker images via `.dockerignore`.

## Current Security Posture

- Local-first inference: chat requests go to a local Ollama runtime configured
  by `OLLAMA_HOST` (default `http://localhost:11434`).
- CORS is restricted to local development origins (`localhost:1420`,
  `localhost:3000`, and their `127.0.0.1` equivalents) in
  `apps/api/app/api.py`.
- **Authentication, authorization, RBAC, audit logging, and TLS termination
  are not implemented yet.** Run the API only on a trusted machine or behind a
  secured reverse proxy with authentication.
- Do not expose the Ollama port (`11434`) to untrusted networks.

## Planned Controls

Per `docs/architecture.md` and `docs/PRD.md`, Version 1 targets JWT
authentication, role-based access control, local AI execution, audit logging,
and secure file uploads, with MFA, SSO, LDAP, and Active Directory in future
versions.

## Dependency Management

Dependencies are pinned in `uv.lock` and reviewed by CI. Keep Python and
dependencies updated, and run `uv run pytest -q` plus `uv run ruff check .`
before submitting changes.
