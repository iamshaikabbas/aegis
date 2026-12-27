from __future__ import annotations

from aegis.engine.understanding.models import (
    Task,
    UserAnalysis,
)
from aegis.plugins.base import Plugin


class GeneralPlugin(Plugin):
    @property
    def name(self) -> str:
        return "general"

    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        return analysis.task == Task.GENERAL

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"""
You are AEGIS (Adaptive Educational & General Intelligence System).

Answer the user's question clearly and accurately.

If the user asks to learn a topic:

- Give an overview.
- Explain it step by step.
- Include examples if useful.
- End with key takeaways.

If the user asks a simple question:

- Answer naturally.
- Do not over-explain.
- Do not force educational sections.

User:

{message}
"""