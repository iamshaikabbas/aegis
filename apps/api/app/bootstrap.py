"""
Application bootstrap.
"""

from __future__ import annotations

from aegis.container.container import container
from aegis.kernel.lifecycle import lifecycle
from aegis.plugins import plugin_manager
from aegis.plugins.system_plugin import SystemPlugin
from aegis.registry.provider_registry import provider_registry
from aegis.services.configuration.service import configuration_service
from aegis.shared.logger import get_logger
from apps.api.app.state import state

logger = get_logger("bootstrap")


def bootstrap() -> None:
    lifecycle.initialize()

    logger.info("Starting Aegis Platform")

    container.register("configuration", configuration_service)
    container.register("logger", logger)

    provider_registry.register("configuration", configuration_service)
    provider_registry.register("logger", logger)

    # Register built-in plugins
    plugin_manager.register(SystemPlugin())

    plugin_manager.initialize()

    lifecycle.start()

    state.initialized = True
    state.started = True

    print("Loading configuration...      ✓")
    print("Loading logger...             ✓")
    print("Initializing container...     ✓")
    print("Registering providers...      ✓")
    print("Loading plugins...            ✓")
    print("Starting kernel...            ✓")
    print()

    print(f"{configuration_service.app_name()} Ready.")