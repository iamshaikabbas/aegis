from __future__ import annotations

from collections import deque


class Context:
    def __init__(self, size: int = 10) -> None:
        self._history = deque(maxlen=size)

    def add(
        self,
        role: str,
        message: str,
    ) -> None:
        self._history.append(
            {
                "role": role,
                "message": message,
            }
        )

    def history(self) -> list[dict[str, str]]:
        return list(self._history)

    def last_user_message(self) -> str | None:
        for item in reversed(self._history):
            if item["role"] == "user":
                return item["message"]
        return None

    def clear(self) -> None:
        self._history.clear()


context = Context()