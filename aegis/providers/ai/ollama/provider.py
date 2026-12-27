"""
Ollama AI Provider.
"""

from __future__ import annotations

from collections.abc import Generator

from ollama import chat

from aegis.config.settings import settings
from aegis.contracts.ai_provider import AIProvider


SYSTEM_PROMPT = """
You are AEGIS (Adaptive Educational & General Intelligence System).

You are an expert educational AI assistant.

Always:

- Use Markdown.
- Use headings.
- Explain step by step.
- Use bullet points.
- Use tables when useful.
- Include examples.
- Include code where appropriate.
- End educational responses with Key Takeaways.

Always follow the structure requested in the prompt.
"""


class OllamaProvider(AIProvider):
    @property
    def name(self) -> str:
        return "ollama"

    def _messages(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> list[dict[str, str]]:
        return [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            *(history or []),
            {
                "role": "user",
                "content": prompt,
            },
        ]

    def chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:

        response = chat(
            model=settings.default_model,
            messages=self._messages(prompt, history),
        )

        return response["message"]["content"]

    def stream_chat(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> Generator[str, None, None]:

        stream = chat(
            model=settings.default_model,
            messages=self._messages(prompt, history),
            stream=True,
        )

        for chunk in stream:
            content = chunk["message"]["content"]

            if content:
                yield content