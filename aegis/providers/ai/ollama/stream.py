"""
Ollama streaming provider.
"""

from ollama import chat


def stream_chat(message: str):
    stream = chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": message,
            }
        ],
        stream=True,
    )

    for chunk in stream:
        yield chunk["message"]["content"]