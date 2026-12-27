"""
Plugin Manager.
"""

from __future__ import annotations

from typing import cast

from aegis.engine.understanding.models import UserAnalysis
from aegis.plugins.base import Plugin


class PluginManager:
    def __init__(self) -> None:
        self._plugins: dict[str, object] = {}

    def register(self, plugin: object) -> None:
        name = getattr(plugin, "name", None)

        if not isinstance(name, str) or not name:
            raise ValueError("Plugin must define a non-empty 'name' attribute")

        self._plugins[name] = plugin

    def get(self, name: str) -> object:
        return self._plugins[name]

    def names(self) -> list[str]:
        return list(self._plugins)

    def all(self) -> list[object]:
        return list(self._plugins.values())

    def initialize(self) -> None:
        for plugin in self._plugins.values():
            hook = getattr(plugin, "initialize", None)
            if callable(hook):
                hook()

    def shutdown(self) -> None:
        for plugin in self._plugins.values():
            hook = getattr(plugin, "shutdown", None)
            if callable(hook):
                hook()

    def resolve(self, analysis: UserAnalysis) -> Plugin:
        for plugin in self._plugins.values():
            can_handle = getattr(plugin, "can_handle", None)
            if callable(can_handle) and can_handle(analysis):
                return cast(Plugin, plugin)

        fallback = self._plugins.get("general")
        if isinstance(fallback, Plugin):
            return fallback

        raise LookupError("No plugin can handle this analysis")


plugin_manager = PluginManager()
