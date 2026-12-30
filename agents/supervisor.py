
import re

from agents.triage_agent import classify_issue
from agents.knowledge_agent import search_policy
from agents.reply_writer_agent import write_reply
from tools.order_tool import get_order_status
from guards import check_response, check_prompt_injection
from tracing import reset_traces, trace_agent, show_traces
from approval import submit_for_approval



ROUTING_MAP = {
    "Refund": "standard_support",
    "Return": "standard_support",
    "Damaged Product": "standard_support",
    "Order Status": "order_status",
    "General": "standard_support"
}


def run_standard_support(customer_message, issue_category):
    """Find policy information, write a reply, and run safety checks."""
    print("[FILE: agents/supervisor.py] run_standard_support() started")
    print("[KNOWLEDGE] Retrieving policy")
    policy = trace_agent("Knowledge Agent", search_policy, customer_message)

    print("[REPLY WRITER] Generating response")
    reply = trace_agent(
        "Reply Writer",
        write_reply,
        customer_message,
        issue_category,
        policy,
    )

    print("[GUARD] Validating response")
    is_valid, guard_message = trace_agent("Guard", check_response, reply, policy)
    print("Guard:", guard_message)

    if not is_valid:
        reply = "We cannot confirm your request based on the available policy."

    # A human must review damaged-product cases before a final response is sent.
    if issue_category == "Damaged Product":
        print("[APPROVAL] Submitting request for human review")
        approval_request = submit_for_approval(customer_message, reply)

        print("\nHuman Approval Required")
        print("Approval Request ID:", approval_request["id"])
        print("Status:", approval_request["status"])

        reply = (
            "Your request has been submitted for human review. "
            "Our support team will review it before providing a final response."
        )

    print("[SUPERVISOR] Standard support workflow completed")
    return policy, reply


def run_order_status(customer_message):
    """Look up an order ID in a customer message and return its status."""
    print("[FILE: agents/supervisor.py] run_order_status() started")
    order_id_match = re.search(r"\bORD\d+\b", customer_message, re.IGNORECASE)

    if not order_id_match:
        print("[ORDER STATUS] No order ID was found")
        return "", "Please share your order ID so we can check its status."

    order_id = order_id_match.group().upper()

    print("[ORDER STATUS] Looking up order")
    status = trace_agent("Order Status Tool", get_order_status, order_id)

    policy = f"Order ID {order_id} has status: {status}."
    reply = f"Your order {order_id} status is: {status}."

    print("[GUARD] Validating response")
    is_valid, guard_message = trace_agent("Guard", check_response, reply, policy)
    print("Guard:", guard_message)

    if not is_valid:
        reply = "We cannot confirm your order status right now."

    print("[SUPERVISOR] Order-status workflow completed")
    return policy, reply


def handle_customer_message(customer_message):
    """Run the full support workflow for one customer message.

    The workflow checks the message, classifies it, selects an agent, and
    returns the category, policy information, and customer-facing reply.
    """
    print("========== SUPERVISOR STARTED ==========")
    print(
        "[FILE: agents/supervisor.py] "
        "handle_customer_message() started"
    )

    reset_traces()
    
    if not customer_message or not customer_message.strip():
        print("[SUPERVISOR] Empty message; workflow stopped")
        print("========== WORKFLOW COMPLETED ==========")
        return "General", "", "Please enter a valid customer message."

    # Check for suspicious instructions before sending the message to an LLM.
    print("[GUARD] Checking message for prompt injection")
    is_suspicious, injection_message = trace_agent(
        "Prompt Injection Check",
        check_prompt_injection,
        customer_message,
    )
    print("Injection Check:", injection_message)

    if is_suspicious:
        print("[SUPERVISOR] Message rejected by prompt-injection check")
        show_traces()
        print("========== WORKFLOW COMPLETED ==========")
        return (
            "General",
            "",
            "Your message could not be processed because it contains "
            "suspicious instructions.",
        )

    print("[TRIAGE] Starting issue classification")
    issue_category = trace_agent(
        "Triage Agent",
        classify_issue,
        customer_message,
    )

    if issue_category is None:
        print("[TRIAGE] No category returned; workflow stopped")
        print("========== WORKFLOW COMPLETED ==========")
        return (
            "General",
            "",
            "We are unable to process your request right now. "
            "Please try again later.",
        )

    workflow = ROUTING_MAP.get(issue_category, "standard_support")
    print("[SUPERVISOR] Selected workflow:", workflow)

    if workflow == "standard_support":
        policy, reply = run_standard_support(customer_message, issue_category)

    elif workflow == "order_status":
        policy, reply = run_order_status(customer_message)

    else:
        print("[SUPERVISOR] No workflow is configured for this category")
        print("========== WORKFLOW COMPLETED ==========")
        return issue_category, "", "No workflow available for this category."

    show_traces()

    print("[SUPERVISOR] Workflow completed successfully")
    print("========== WORKFLOW COMPLETED ==========")
    return issue_category, policy, reply
