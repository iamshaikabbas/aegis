from collections.abc import Generator

from fastapi.testclient import TestClient

from aegis.ai.manager import ai_manager
from aegis.contracts.ai_provider import AIProvider
from aegis.memory.conversation import conversation_memory
from aegis.memory.session import session_manager
from apps.api.app.api import app


class StubProvider(AIProvider):
    @property
    def name(self) -> str:
        return "stub"

    def chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        return f"reply:{prompt}:{len(history or [])}"

    def stream_chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> Generator[str, None, None]:
        yield self.chat(prompt, history)


def test_session_chat_passes_history_and_records_messages():
    ai_manager.register(StubProvider())
    session_manager.get("test-session").clear()

    with TestClient(app) as client:
        first = client.post(
            "/api/v1/session/chat",
            json={"session_id": "test-session", "message": "Hello", "provider": "stub"},
        )
        second = client.post(
            "/api/v1/session/chat",
            json={"session_id": "test-session", "message": "Again", "provider": "stub"},
        )

    assert first.status_code == 200
    assert first.json()["messages"] == 2
    assert second.status_code == 200
    assert second.json()["response"] == "reply:Again:2"
    assert second.json()["messages"] == 4


def test_chat_endpoint_records_conversation_memory():
    ai_manager.register(StubProvider())
    conversation_memory.clear()

    with TestClient(app) as client:
        response = client.post(
            "/api/v1/chat",
            json={"message": "Hi", "provider": "stub"},
        )

    assert response.status_code == 200
    assert response.json()["memory_size"] == 2
    assert conversation_memory.history()[0]["content"] == "Hi"
