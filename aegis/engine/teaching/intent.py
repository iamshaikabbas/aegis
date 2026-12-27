"""
Teaching Intent Definitions
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class TeachingMode(str, Enum):
    GENERAL = "general"

    PROGRAMMING = "programming"

    MATHEMATICS = "mathematics"

    AI = "ai"

    ECE = "ece"

    BUSINESS = "business"

    RESEARCH = "research"

    INTERVIEW = "interview"

    CAREER = "career"

    WRITING = "writing"


@dataclass(slots=True)
class IntentResult:
    mode: TeachingMode

    confidence: float

    reason: str

    title: str

    emoji: str


@dataclass(slots=True)
class LessonTemplate:
    title: str

    sections: list[str]