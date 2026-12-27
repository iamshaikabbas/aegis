from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Generator


class AIProvider(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        ...

    @abstractmethod
    def stream_chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> Generator[str, None, None]:
        ...