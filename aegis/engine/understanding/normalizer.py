"""
Understanding Engine Normalizer.
"""

from __future__ import annotations

import re

from .synonyms import SYNONYMS


def normalize(text: str) -> str:
    text = text.lower().strip()

    text = re.sub(r"[^\w\s#+.-]", " ", text)
    text = re.sub(r"\s+", " ", text)

    words = []

    for word in text.split():
        words.append(SYNONYMS.get(word, word))

    return " ".join(words)