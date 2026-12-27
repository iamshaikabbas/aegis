"""
Teaching Prompt Builder
"""

from __future__ import annotations

from .intent import TeachingMode


def create_prompt(
    user_prompt: str,
    mode: TeachingMode,
) -> str:

    return f"""
Please answer the following request.

Question:

{user_prompt}

Provide:

- Overview
- Explanation
- Important Concepts
- Examples (if applicable)
- Key Takeaways
"""