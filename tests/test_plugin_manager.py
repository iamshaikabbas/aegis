import pytest

from aegis.engine.understanding.models import Intent, Task, UserAnalysis
from aegis.plugins.general.plugin import GeneralPlugin
from aegis.plugins.manager import PluginManager
from aegis.plugins.math.plugin import MathPlugin
from aegis.plugins.system_plugin import SystemPlugin


def _analysis(task: Task) -> UserAnalysis:
    return UserAnalysis(
        original="test",
        normalized="test",
        intent=Intent.QUESTION,
        task=task,
    )


def test_register_and_resolve_by_task():
    manager = PluginManager()
    general = GeneralPlugin()
    math = MathPlugin()

    manager.register(general)
    manager.register(math)

    assert manager.resolve(_analysis(Task.MATH)) is math
    assert manager.resolve(_analysis(Task.GENERAL)) is general
    assert manager.names() == ["general", "math"]
    assert manager.get("math") is math
    assert len(manager.all()) == 2


def test_lifecycle_plugin_is_skipped_during_resolve():
    manager = PluginManager()
    manager.register(SystemPlugin())
    manager.register(GeneralPlugin())

    assert isinstance(manager.resolve(_analysis(Task.EDUCATION)), GeneralPlugin)


def test_fallback_to_general_when_no_plugin_matches():
    manager = PluginManager()
    general = GeneralPlugin()
    manager.register(general)

    assert manager.resolve(_analysis(Task.CODING)) is general


def test_resolve_raises_when_no_match_and_no_general():
    manager = PluginManager()
    manager.register(MathPlugin())

    with pytest.raises(LookupError):
        manager.resolve(_analysis(Task.CODING))


def test_register_requires_a_name():
    manager = PluginManager()

    with pytest.raises(ValueError):
        manager.register(object())


def test_lifecycle_hooks_are_invoked():
    calls: list[str] = []

    class LifecyclePlugin:
        name = "lifecycle"

        def initialize(self) -> None:
            calls.append("initialize")

        def shutdown(self) -> None:
            calls.append("shutdown")

    manager = PluginManager()
    manager.register(LifecyclePlugin())
    manager.initialize()
    manager.shutdown()

    assert calls == ["initialize", "shutdown"]
