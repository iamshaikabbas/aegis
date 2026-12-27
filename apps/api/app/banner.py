"""
Aegis Platform Banner.
"""

from __future__ import annotations

from aegis.kernel.version import VERSION
from apps.api.app.config import settings


def show_banner() -> None:
    """Display the Aegis startup banner."""

    print("=" * 60)
    print(" " * 22 + settings.app.name)
    print(" " * 12 + "Open Enterprise AI Platform")
    print("=" * 60)
    print()

    print(f"Version : {VERSION}")
    print(f"Status  : {settings.app.environment.capitalize()}")
    print()