"""
Chat service.
"""

from __future__ import annotations

from aegis.ai.manager import ai_manager
from aegis.memory.session import session_manager


class ChatService:
    def chat(
        self,
        session_id: str,
        message: str,
        provider: str | None = None,
    ) -> str:
        memory = session_manager.get(session_id)
        history = memory.history()

        memory.add_user(message)

        response = ai_manager.provider(provider).chat(
            prompt=message,
            history=history,
        )

        memory.add_assistant(response)

        return response


chat_service = ChatService()