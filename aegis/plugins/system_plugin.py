"""
System Plugin.
"""

from __future__ import annotations

from aegis.contracts.plugin import Plugin


class SystemPlugin(Plugin):
    @property
    def name(self) -> str:
        return "system"

    @property
    def version(self) -> str:
        return "0.1.0"

    def initialize(self) -> None:
        print("✓ System Plugin Loaded")

    def shutdown(self) -> None:
        print("✓ System Plugin Stopped")