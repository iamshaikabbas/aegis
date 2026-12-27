from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Intent(str, Enum):
    GREETING = "greeting"
    CASUAL = "casual"
    QUESTION = "question"
    REQUEST = "request"
    LEARN = "learn"
    DEBUG = "debug"
    WRITE = "write"
    COMPARE = "compare"
    UNKNOWN = "unknown"


class Task(str, Enum):
    CONVERSATION = "conversation"
    EDUCATION = "education"
    CODING = "coding"
    DSA = "dsa"
    AI = "ai"
    MATH = "math"
    ECE = "ece"
    WRITING = "writing"
    GENERAL = "general"


@dataclass(slots=True)
class UserAnalysis:
    original: str

    normalized: str

    intent: Intent

    task: Task

    entities: list[str] = field(default_factory=list)

    confidence: float = 1.0