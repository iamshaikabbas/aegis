"""
AEGIS Teaching Intent Detector
"""

from __future__ import annotations

from .intent import (
    IntentResult,
    TeachingMode,
)

KEYWORDS = {
    TeachingMode.PROGRAMMING: [
        "python",
        "java",
        "c++",
        "cpp",
        "c",
        "javascript",
        "typescript",
        "react",
        "node",
        "algorithm",
        "binary search",
        "linked list",
        "tree",
        "graph",
        "leetcode",
        "code",
        "debug",
        "api",
    ],
    TeachingMode.MATHEMATICS: [
        "math",
        "mathematics",
        "solve",
        "equation",
        "calculus",
        "integral",
        "matrix",
        "vector",
        "statistics",
        "probability",
        "algebra",
        "geometry",
    ],
    TeachingMode.AI: [
        "ai",
        "machine learning",
        "deep learning",
        "transformer",
        "cnn",
        "llm",
        "gpt",
        "bert",
        "rag",
        "embedding",
        "ollama",
        "agent",
    ],
    TeachingMode.ECE: [
        "ece",
        "otfs",
        "ofdm",
        "antenna",
        "signal",
        "communication",
        "embedded",
        "arduino",
        "esp32",
        "vlsi",
        "fpga",
    ],
    TeachingMode.BUSINESS: [
        "business",
        "finance",
        "bank",
        "analytics",
        "excel",
        "power bi",
        "marketing",
        "gdp",
    ],
    TeachingMode.RESEARCH: [
        "research",
        "paper",
        "ieee",
        "journal",
        "survey",
        "citation",
    ],
    TeachingMode.INTERVIEW: [
        "interview",
        "placement",
        "resume",
        "technical interview",
        "oa",
    ],
    TeachingMode.CAREER: [
        "career",
        "job",
        "roadmap",
        "salary",
        "internship",
    ],
    TeachingMode.WRITING: [
        "write",
        "email",
        "essay",
        "report",
        "documentation",
    ],
}


def _title(mode: TeachingMode) -> str:
    return {
        TeachingMode.PROGRAMMING: "Programming",
        TeachingMode.MATHEMATICS: "Mathematics",
        TeachingMode.AI: "Artificial Intelligence",
        TeachingMode.ECE: "Electronics & Communication",
        TeachingMode.BUSINESS: "Business",
        TeachingMode.RESEARCH: "Research",
        TeachingMode.INTERVIEW: "Interview",
        TeachingMode.CAREER: "Career",
        TeachingMode.WRITING: "Writing",
    }.get(mode, "General")


def _emoji(mode: TeachingMode) -> str:
    return {
        TeachingMode.PROGRAMMING: "💻",
        TeachingMode.MATHEMATICS: "📐",
        TeachingMode.AI: "🤖",
        TeachingMode.ECE: "📡",
        TeachingMode.BUSINESS: "📊",
        TeachingMode.RESEARCH: "🔬",
        TeachingMode.INTERVIEW: "🎯",
        TeachingMode.CAREER: "🚀",
        TeachingMode.WRITING: "✍️",
    }.get(mode, "🧠")


def detect_intent(prompt: str) -> IntentResult:
    text = prompt.lower()

    best_mode = TeachingMode.GENERAL
    score = 0

    for mode, words in KEYWORDS.items():
        current = sum(1 for word in words if word in text)

        if current > score:
            score = current
            best_mode = mode

    confidence = 0.5 if score == 0 else min(score / 5, 1.0)

    return IntentResult(
        mode=best_mode,
        confidence=confidence,
        reason=f"{score} keyword(s) matched.",
        title=_title(best_mode),
        emoji=_emoji(best_mode),
    )