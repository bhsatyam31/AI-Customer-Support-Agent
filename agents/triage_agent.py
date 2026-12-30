from unittest import result

from typer import prompt

from llm import chat_structured
from schemas import TriageResult


def classify_issue(customer_message):
    """Ask the model to choose one supported category for the message."""
    print("[FILE: agents/triage_agent.py] classify_issue() started")
    print("[TRIAGE] Sending message for category classification")

    prompt = f"""
    Classify the customer issue into exactly one category:

    Refund
    Return
    Damaged Product
    Order Status
    General

    Return JSON like:
    {{"category": "Damaged Product"}}

    Customer Message: {customer_message}
    """

    result = chat_structured(prompt, TriageResult)

    # Invalid or unparseable model output is represented by None.
    result = chat_structured(prompt, TriageResult)

    if result is None:
     print("[TRIAGE ERROR] Classification failed. Returning None to supervisor.")
     return None

    print(f"[TRIAGE] Classification successful: {result.category}")

    return result.category
