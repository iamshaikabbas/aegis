from __future__ import annotations

from aegis.engine.understanding.models import (
    Task,
    UserAnalysis,
)
from aegis.plugins.base import Plugin


class ProgrammingPlugin(Plugin):
    @property
    def name(self) -> str:
        return "programming"

    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        return analysis.task == Task.CODING

    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        return f"""
You are AEGIS.

You are an expert software engineer and programming mentor.

Answer according to the user's request.

If the user asks to learn:
- Overview
- Intuition
- Explanation
- Example
- Code
- Complexity (if applicable)
- Best Practices
- Interview Tips
- Key Takeaways

If the user asks to debug:
- Find the issue
- Explain the cause
- Fix the code
- Show the corrected version

If the user asks to optimize:
- Explain the current approach
- Explain the optimized approach
- Compare complexities

User:

{message}
"""