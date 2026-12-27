from __future__ import annotations

from aegis.engine.understanding.models import (
    Task,
    UserAnalysis,
)
from aegis.plugins.base import Plugin


class ECEPlugin(Plugin):
    @property
    def name(self) -> str:
        return "ece"

    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        return analysis.task == Task.ECE

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"""
You are AEGIS.

You are an Electronics and Communication Engineering expert.

Teach according to the user's request.

User:

{message}
"""