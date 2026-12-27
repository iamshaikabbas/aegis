"""
Application state.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class AppState:
    initialized: bool = False
    started: bool = False


state = AppState()