from __future__ import annotations

import re


PLATFORMS = {
    "leetcode",
    "codeforces",
    "codechef",
    "spoj",
    "atcoder",
    "geeksforgeeks",
    "hackerrank",
    "github",
    "gitlab",
}

TECHNOLOGIES = {
    "python",
    "java",
    "c++",
    "javascript",
    "react",
    "fastapi",
    "sql",
    "docker",
    "ollama",
    "llama",
    "transformer",
    "machine learning",
    "deep learning",
}


def extract_entities(text: str) -> list[str]:
    text = text.lower()

    entities: list[str] = []

    for item in PLATFORMS:
        if item in text:
            entities.append(item)

    for item in TECHNOLOGIES:
        if item in text:
            entities.append(item)

    numbers = re.findall(r"\b\d+\b", text)

    entities.extend(numbers)

    return sorted(set(entities))