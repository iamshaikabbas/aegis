"""
Provider Registry.
"""

from __future__ import annotations

from typing import Any


class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: dict[str, Any] = {}

    def register(self, name: str, provider: Any) -> None:
        self._providers[name] = provider

    def get(self, name: str) -> Any:
        return self._providers[name]

    def has(self, name: str) -> bool:
        return name in self._providers

    def list(self) -> list[str]:
        return sorted(self._providers.keys())


provider_registry = ProviderRegistry()