from llm import chat


def write_reply(customer_message, issue_category, policy_information):
    """Ask the language model to draft a reply grounded in policy text."""
    print("[FILE: agents/reply_writer_agent.py] write_reply() started")
    print("[REPLY WRITER] Preparing a response from the supplied policy")

    prompt = f"""
    You are a professional customer support assistant.

    Customer Message: {customer_message}
    Issue Category: {issue_category}
    Policy Information: {policy_information}

    Instructions:
    - Be polite and helpful.
    - Use only facts explicitly stated in the policy.
    - Do not assume who caused the damage.
    - Do not invent exceptions or alternative procedures.
    - Do not decide return eligibility if the policy does not specify it.
    - If the policy does not cover the customer's situation, say so and ask
      the customer to contact support for clarification.
    - Never invent email addresses, phone numbers, URLs, or other contact
      details. If the policy does not provide contact details, ask the
      customer to contact customer support.

    Write the final customer response.
    """

    response = chat(prompt)
    print("[REPLY WRITER] Response generation completed")
    return response