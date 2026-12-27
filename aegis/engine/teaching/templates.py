"""
Teaching Templates
"""

from __future__ import annotations

from .intent import (
    LessonTemplate,
    TeachingMode,
)


def get_template(mode: TeachingMode) -> LessonTemplate:
    return LessonTemplate(
        title="General",
        sections=[
            "Overview",
            "Explanation",
            "Summary",
        ],
    )