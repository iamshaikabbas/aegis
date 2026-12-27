"""
Plugin Base.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from aegis.engine.understanding.models import UserAnalysis


class Plugin(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def can_handle(
        self,
        analysis: UserAnalysis,
    ) -> bool:
        ...

    @abstractmethod
    def build_prompt(
        self,
        message: str,
        analysis: UserAnalysis | None = None,
    ) -> str:
        ...

    def post_process(
        self,
        response: str,
    ) -> str:
        return response