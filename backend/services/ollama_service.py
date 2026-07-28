from ollama import chat

from backend.utils.config import MODEL


def ask_llm(message: str) -> str:
    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": message,
            }
        ],
    )

    return response["message"]["content"]