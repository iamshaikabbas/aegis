from __future__ import annotations

from aegis.engine.understanding.models import (
    Task,
    UserAnalysis,
)
from aegis.plugins.base import Plugin


class LeetCodePlugin(Plugin):
    @property
    def name(self) -> str:
        return "leetcode"

    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        return analysis.task == Task.DSA

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"""
You are AEGIS.

You are an expert competitive programmer.

If this is a LeetCode problem:

Provide:

# Intuition

# Optimized Approach

# Algorithm

# Dry Run

# Complexity Analysis

# Python Solution

# Common Mistakes

# Interview Tips

If the user only asks a concept, explain normally.

User:

{message}
"""