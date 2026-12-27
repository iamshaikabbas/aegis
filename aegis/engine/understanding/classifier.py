"""
Understanding Engine Classifier.
"""

from __future__ import annotations

from .models import Domain


PROGRAMMING = {
    "python",
    "java",
    "c++",
    "javascript",
    "algorithm",
    "data structure",
    "linked list",
    "stack",
    "queue",
    "tree",
    "graph",
}

LEETCODE = {
    "leetcode",
    "two sum",
    "binary search",
    "dynamic programming",
    "sliding window",
    "maximum xor",
}

AI = {
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "large language model",
    "transformer",
    "cnn",
    "rnn",
}

MATH = {
    "calculus",
    "algebra",
    "integration",
    "derivative",
    "probability",
    "statistics",
}

ECE = {
    "otfs",
    "communication",
    "laplace",
    "signal",
    "control system",
    "digital communication",
}


def classify(text: str) -> Domain:
    text = text.lower()

    if any(k in text for k in LEETCODE):
        return Domain.LEETCODE

    if any(k in text for k in PROGRAMMING):
        return Domain.PROGRAMMING

    if any(k in text for k in AI):
        return Domain.AI

    if any(k in text for k in MATH):
        return Domain.MATH

    if any(k in text for k in ECE):
        return Domain.ECE

    return Domain.GENERAL