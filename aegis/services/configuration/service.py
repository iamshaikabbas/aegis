"""
Configuration Service.
"""

from __future__ import annotations

from apps.api.app.config import settings


class ConfigurationService:
    def app_name(self) -> str:
        return settings.app.name

    def version(self) -> str:
        return settings.app.version

    def environment(self) -> str:
        return settings.app.environment


configuration_service = ConfigurationService()