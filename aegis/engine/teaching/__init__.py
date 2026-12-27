"""
AEGIS Teaching Engine
"""

from .intent import (
    TeachingMode,
    IntentResult,
)

from .detector import detect_intent

from .templates import (
    LessonTemplate,
    get_template,
)

from .prompts import create_prompt

__all__ = [
    "TeachingMode",
    "IntentResult",
    "LessonTemplate",
    "detect_intent",
    "get_template",
    "create_prompt",
]