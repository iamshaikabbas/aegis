"""
Understanding Engine Intent Detector.
"""

from __future__ import annotations

from .models import Intent


INTENTS = {
    Intent.EXPLAIN: [
        "explain",
        "what",
        "why",
        "how",
        "teach",
        "understand",
    ],
    Intent.DEBUG: [
        "debug",
        "fix",
        "error",
        "issue",
        "bug",
    ],
    Intent.OPTIMIZE: [
        "optimize",
        "better",
        "improve",
        "efficient",
    ],
    Intent.COMPARE: [
        "compare",
        "difference",
        "vs",
        "versus",
    ],
    Intent.GENERATE: [
        "generate",
        "create",
        "write",
        "build",
    ],
    Intent.ROADMAP: [
        "roadmap",
        "plan",
        "learning path",
    ],
    Intent.INTERVIEW: [
        "interview",
        "questions",
    ],
    Intent.QUIZ: [
        "quiz",
        "mcq",
        "test",
    ],
    Intent.NOTES: [
        "notes",
        "summary",
        "cheatsheet",
    ],
}


def detect(text: str) -> Intent:
    text = text.lower()

    for intent, keywords in INTENTS.items():
        if any(keyword in text for keyword in keywords):
            return intent

    return Intent.LEARN