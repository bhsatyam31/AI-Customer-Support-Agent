
from agents.supervisor import handle_customer_message


def main():
    """Run one example customer-support conversation."""
    print("========== MAIN STARTED ==========")
    print("[FILE: main.py] main() started")

    message = "My product arrived damaged. I want a replacement."

    # The supervisor coordinates the agents and returns the final result.
    print("[MAIN] Calling supervisor.handle_customer_message()")
    category, policy, reply = handle_customer_message(message)
    print("[MAIN] Supervisor workflow returned")

    print("Category:", category)
    print("Policy:", policy)
    print("\nAI Reply:", reply)
    print("========== MAIN COMPLETED ==========")


if __name__ == "__main__":
    main()
