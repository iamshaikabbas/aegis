"""
AI Service
"""

from __future__ import annotations

from collections.abc import Generator

from aegis.ai.manager import ai_manager
from aegis.engine.understanding import (
    analyze,
    decide,
)
from aegis.plugins import plugin_manager


class AIService:
    def _build_prompt(
        self,
        message: str,
    ) -> str:

        analysis = analyze(message)

        print("\n" + "=" * 80)
        print("USER ANALYSIS")
        print("=" * 80)
        print(analysis)
        print("=" * 80)

        decision = decide(analysis)

        print("DECISION")
        print("=" * 80)
        print(decision)
        print("=" * 80)

        if decision == "conversation":
            prompt = f"""
You are AEGIS.

The user is having a normal conversation.

Rules:

- Reply naturally.
- Keep the response under two sentences.
- Do not teach.
- Do not explain concepts.
- Do not generate notes.
- Do not generate examples.
- Be friendly.

User:

{message}
"""

            print("PROMPT")
            print("=" * 80)
            print(prompt)
            print("=" * 80)

            return prompt

        plugin = plugin_manager.resolve(
            analysis,
        )

        print("PLUGIN")
        print("=" * 80)
        print(plugin.name)
        print("=" * 80)

        prompt = plugin.build_prompt(
            message,
            analysis,
        )

        print("PROMPT")
        print("=" * 80)
        print(prompt)
        print("=" * 80)

        return prompt

    def chat(
        self,
        message: str,
        provider: str | None = None,
    ) -> str:

        prompt = self._build_prompt(
            message,
        )

        return ai_manager.chat(
            prompt,
            provider,
        )

    def stream(
        self,
        message: str,
        provider: str | None = None,
    ) -> Generator[str, None, None]:

        prompt = self._build_prompt(
            message,
        )

        yield from ai_manager.stream_chat(
            prompt,
            provider,
        )


ai_service = AIService()