from unittest.mock import patch
from types import SimpleNamespace

from llm import chat_structured
from schemas import TriageResult


def fake_response(content):
    """Build the small response object expected from the Groq client."""
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=content)
            )
        ]
    )


def main():
    """Demonstrate how structured chat handles invalid model responses."""
    with patch(
        "llm.client.chat.completions.create",
        return_value=fake_response("{invalid json"),
    ):
        result = chat_structured("test", TriageResult)
        print("Invalid JSON result:", result)

    with patch(
        "llm.client.chat.completions.create",
        return_value=fake_response('{"category": "Chargeback"}'),
    ):
        result = chat_structured("test", TriageResult)
        print("Invalid category result:", result)


if __name__ == "__main__":
    main()