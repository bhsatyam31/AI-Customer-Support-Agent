
from unittest.mock import patch
from groq import APITimeoutError

from llm import chat, chat_structured


def test_chat_timeout():
    with patch(
        "llm.client.chat.completions.create",
        side_effect=APITimeoutError(request=None)
    ):
        result = chat("Hello")

        assert result is None
        print("[TEST PASSED] chat() handles timeout")


def test_structured_chat_timeout():
    with patch(
        "llm.client.chat.completions.create",
        side_effect=APITimeoutError(request=None)
    ):
        result = chat_structured("Classify this message", dict)

        assert result is None
        print("[TEST PASSED] chat_structured() handles timeout")


if __name__ == "__main__":
    test_chat_timeout()
    test_structured_chat_timeout()

    print("\nAll timeout tests passed!")
