from unittest.mock import patch

from agents.triage_agent import classify_issue
from agents.supervisor import handle_customer_message


def test_triage_api_failure():
    with patch(
        "agents.triage_agent.chat_structured",
        return_value=None
    ):
        result = classify_issue("I want to return my product")

        assert result is None
        print("[TEST PASSED] Triage handles API failure")


def test_supervisor_api_failure():
    with patch(
        "agents.triage_agent.chat_structured",
        return_value=None
    ):
        category, policy, reply = handle_customer_message(
            "I want to return my product"
        )

        assert category == "General"
        assert policy == ""
        assert "try again later" in reply.lower()

        print("[TEST PASSED] Supervisor returns fallback response")


if __name__ == "__main__":
    test_triage_api_failure()
    test_supervisor_api_failure()

    print("\nAll LLM failure handling tests passed!")