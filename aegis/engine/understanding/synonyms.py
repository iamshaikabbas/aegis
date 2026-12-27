"""
Understanding Engine Synonyms.

Maps abbreviations, common typos, and shorthand
to their normalized forms.
"""

from __future__ import annotations

SYNONYMS: dict[str, str] = {
    # Programming
    "py": "python",
    "pyhton": "python",
    "pthon": "python",
    "js": "javascript",
    "cpp": "c++",
    "cpp17": "c++17",
    "c#": "csharp",

    # DSA
    "bs": "binary search",
    "binry": "binary",
    "srch": "search",
    "bst": "binary search tree",
    "bt": "binary tree",
    "ll": "linked list",
    "dll": "doubly linked list",
    "dp": "dynamic programming",
    "uf": "union find",
    "dsu": "disjoint set union",
    "mst": "minimum spanning tree",
    "lca": "lowest common ancestor",

    # AI
    "ml": "machine learning",
    "dl": "deep learning",
    "llm": "large language model",
    "cnn": "convolutional neural network",
    "rnn": "recurrent neural network",
    "gan": "generative adversarial network",

    # General
    "algo": "algorithm",
    "algos": "algorithms",
    "ques": "question",
    "quesn": "question",
    "imp": "important",
}