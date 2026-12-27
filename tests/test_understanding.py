from aegis.engine.understanding import analyze, decide
from aegis.engine.understanding.models import Intent, Task
from aegis.plugins import plugin_manager


def test_greeting_is_conversation():
    analysis = analyze("Hello!")

    assert analysis.intent == Intent.GREETING
    assert analysis.task == Task.CONVERSATION
    assert decide(analysis) == "conversation"


def test_coding_message_routes_to_programming_plugin():
    analysis = analyze("Explain this FastAPI code")

    assert analysis.task == Task.CODING
    assert decide(analysis) == "programming"

    plugin = plugin_manager.resolve(analysis)
    assert plugin.name == "programming"
    assert "Explain this FastAPI code" in plugin.build_prompt(analysis.original, analysis)


def test_default_plugin_registrations():
    assert set(plugin_manager.names()) >= {
        "general",
        "programming",
        "leetcode",
        "ai",
        "math",
        "ece",
    }
