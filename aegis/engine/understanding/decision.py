from __future__ import annotations

from .models import Task, UserAnalysis


def decide(analysis: UserAnalysis) -> str:
    match analysis.task:
        case Task.CONVERSATION:
            return "conversation"

        case Task.CODING:
            return "programming"

        case Task.DSA:
            return "leetcode"

        case Task.AI:
            return "ai"

        case Task.MATH:
            return "math"

        case Task.ECE:
            return "ece"

        case Task.WRITING:
            return "writing"

        case _:
            return "general"