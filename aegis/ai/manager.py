"""
AI Manager.
"""

from __future__ import annotations

from collections.abc import Generator

from aegis.contracts.ai_provider import AIProvider
from aegis.providers.ai.ollama.provider import OllamaProvider


class AIManager:
    def __init__(self) -> None:
        self._providers: dict[str, AIProvider] = {}
        self._default = "ollama"

        self.register(OllamaProvider())

    def register(
        self,
        provider: AIProvider,
    ) -> None:
        self._providers[provider.name] = provider

    def provider(
        self,
        name: str | None = None,
    ) -> AIProvider:
        return self._providers[name or self._default]

    def chat(
        self,
        prompt: str,
        provider: str | None = None,
    ) -> str:

        return self.provider(
            provider,
        ).chat(
            prompt,
        )

    def stream_chat(
        self,
        prompt: str,
        provider: str | None = None,
    ) -> Generator[str, None, None]:

        yield from self.provider(
            provider,
        ).stream_chat(
            prompt,
        )

    def providers(self) -> list[str]:
        return sorted(
            self._providers.keys()
        )


ai_manager = AIManager()