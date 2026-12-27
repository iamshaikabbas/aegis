"""
Conversation Router.
"""

from __future__ import annotations

from enum import Enum


class Route(str, Enum):
    GREETING = "greeting"
    CASUAL = "casual"
    EDUCATION = "education"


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
    "thanks",
    "thank you",
    "bye",
    "goodbye",
    "who are you",
    "how are you",
    "what can you do",
}


def route(message: str) -> Route:
    text = message.lower().strip()

    if text in GREETINGS:
        return Route.GREETING

    if text in CASUAL:
        return Route.CASUAL

    return Route.EDUCATION