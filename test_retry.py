
from unittest.mock import patch
from groq import APITimeoutError

from llm import chat


def test_retry_mechanism():
    with patch(
        "llm.client.chat.completions.create",
        side_effect=APITimeoutError(request=None)
    ) as mock_api:

        with patch("llm.time.sleep") as mock_sleep:
            result = chat("Test retry mechanism")

            assert result is None
            assert mock_api.call_count == 3
            assert mock_sleep.call_count == 2

            print("[TEST PASSED] API was called 3 times")
            print("[TEST PASSED] Two retries were performed")
            print("[TEST PASSED] Final failure returned None")


if __name__ == "__main__":
    test_retry_mechanism()
    print("\nAll retry tests passed!")
