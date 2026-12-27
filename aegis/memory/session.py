"""
Session manager.
"""

from __future__ import annotations

from aegis.memory.conversation import ConversationMemory


class SessionManager:
    def __init__(self) -> None:
        self._sessions: dict[str, ConversationMemory] = {}

    def get(self, session_id: str) -> ConversationMemory:
        if session_id not in self._sessions:
            self._sessions[session_id] = ConversationMemory()

        return self._sessions[session_id]


session_manager = SessionManager()