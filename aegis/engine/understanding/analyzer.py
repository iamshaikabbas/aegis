from __future__ import annotations

from .models import Intent, Task, UserAnalysis
from .normalizer import normalize


GREETINGS = {
    "hi",
    "hello",
    "hey",
    "hii",
    "heyy",
    "good morning",
    "good afternoon",
    "good evening",
}

CASUAL = {
    "ok",
    "okay",
    "thanks",
    "thank you",
    "thx",
    "bye",
    "goodbye",
    "yes",
    "no",
    "fine",
    "cool",
    "nice",
    "great",
    "awesome",
}


def analyze(message: str) -> UserAnalysis:
    text = normalize(message)

    if text in GREETINGS:
        return UserAnalysis(
            original=message,
            normalized=text,
            intent=Intent.GREETING,
            task=Task.CONVERSATION,
            confidence=1.0,
        )

    if text in CASUAL:
        return UserAnalysis(
            original=message,
            normalized=text,
            intent=Intent.CASUAL,
            task=Task.CONVERSATION,
            confidence=1.0,
        )

    if "leetcode" in text:
        task = Task.DSA

    elif any(
        word in text
        for word in (
            "python",
            "java",
            "c++",
            "javascript",
            "react",
            "fastapi",
            "sql",
        )
    ):
        task = Task.CODING

    elif any(
        word in text
        for word in (
            "machine learning",
            "deep learning",
            "transformer",
            "llm",
            "neural network",
        )
    ):
        task = Task.AI

    elif any(
        word in text
        for word in (
            "laplace",
            "otfs",
            "communication",
            "signal",
        )
    ):
        task = Task.ECE

    else:
        task = Task.EDUCATION

    from .entities import extract_entities

    return UserAnalysis(
        original=message,
        normalized=text,
        intent=Intent.QUESTION,
        task=task,
        entities=extract_entities(text),
        confidence=0.8,
    )