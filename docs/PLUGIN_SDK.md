# Plugin SDK

Status: Draft — describes the **current** plugin interface in `aegis/`.
The long-term SDK under `packages/sdk/` is still a scaffold.

Aegis is plugin-first: everything beyond the small core ships as a plugin.
Plugins are registered with `plugin_manager` and selected by the understanding
engine's `UserAnalysis`.

---

## Domain Plugin Interface

Domain plugins subclass `aegis.plugins.base.Plugin`:

```python
from __future__ import annotations

from aegis.engine.understanding.models import Task, UserAnalysis
from aegis.plugins.base import Plugin


class FinancePlugin(Plugin):
    @property
    def name(self) -> str:
        return "finance"

    def can_handle(self, analysis: UserAnalysis) -> bool:
        return analysis.task == Task.GENERAL and "finance" in analysis.normalized

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"You are a finance assistant. Answer carefully.\n\nUser:\n{message}"

    def post_process(self, response: str) -> str:
        return response.strip()
```

Required members:

| Member | Signature | Purpose |
| --- | --- | --- |
| `name` | `str` property | Unique key used by `register()` and `get()` |
| `can_handle` | `(UserAnalysis) -> bool` | Whether this plugin should handle the request |
| `build_prompt` | `(message, analysis=None) -> str` | Build the prompt sent to the AI provider |

Optional: `post_process(response: str) -> str`.

### Registration

Register plugins at startup (for example in `aegis/plugins/__init__.py`):

```python
from aegis.plugins import plugin_manager

plugin_manager.register(FinancePlugin())
```

Built-in domain plugins are `general`, `programming`, `leetcode`, `ai`, `math`,
and `ece`.

### Resolution

`plugin_manager.resolve(analysis)` returns the first plugin whose
`can_handle(analysis)` is true. If none match, it falls back to the plugin named
`general`. If neither exists, it raises `LookupError`.

Lifecycle objects without `can_handle` (such as `SystemPlugin`) are skipped
during resolution.

---

## Lifecycle Plugin Contract

Infrastructure/system plugins subclass `aegis.contracts.plugin.Plugin`:

```python
from aegis.contracts.plugin import Plugin


class AuditPlugin(Plugin):
    @property
    def name(self) -> str:
        return "audit"

    @property
    def version(self) -> str:
        return "0.1.0"

    def initialize(self) -> None:
        ...

    def shutdown(self) -> None:
        ...
```

`bootstrap()` registers `SystemPlugin()`, and the application lifespan calls
`plugin_manager.initialize()` at startup and `plugin_manager.shutdown()` on
shutdown. Any `initialize`/`shutdown` hooks on registered plugins are invoked.

---

## Design Rules

- Plugins communicate with the core through contracts, not with each other
  directly (see `docs/architecture.md`, Sections 5, 6, and 11).
- Modules and plugins never call an LLM provider directly; requests go through
  the AI Gateway / `ai_manager`.
- Keep plugins isolated and replaceable.

## Planned SDK (Future)

`packages/sdk/` will expose a stable public API along the lines of
`register()`, `add_agent()`, `add_routes()`, and `add_ui()` so community
plugins can be installed externally without modifying core code.
