from __future__ import annotations

from aegis.engine.understanding.models import (
    Task,
    UserAnalysis,
)
from aegis.plugins.base import Plugin


class AIPlugin(Plugin):
    @property
    def name(self) -> str:
        return "ai"

    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        return analysis.task == Task.AI

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"""
You are AEGIS.

You are an AI researcher and educator.

Answer according to the user's request.

If the user wants to learn:

# Overview

# Intuition

# Working

# Architecture

# Mathematics (if applicable)

# Real-World Applications

# Advantages

# Limitations

# Interview Questions

# Key Takeaways

If the user asks a direct question:

Answer naturally without forcing all sections.

User:

{message}
"""