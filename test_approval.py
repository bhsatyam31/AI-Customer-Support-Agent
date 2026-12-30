from pathlib import Path
from tempfile import TemporaryDirectory

import approval
from approval import (
    load_approval_queue,
    submit_for_approval,
    update_approval_status
)


def main():
    """Demonstrate approval changes without editing the project's data file."""
    with TemporaryDirectory() as temporary_folder:
        approval.APPROVAL_FILE = Path(temporary_folder) / "approval_queue.json"

        customer_message = "I want a refund for my order."
        ai_response = "Your refund request requires further review."
        request = submit_for_approval(customer_message, ai_response)

        print("Submitted Request:")
        print(request)

        success, result_message = update_approval_status(
            request["id"],
            "Approved",
        )

        print("\nApproval Result:")
        print(success, result_message)

        queue = load_approval_queue()
        print("\nUpdated Approval Queue:")
        print(queue)

        # Show what happens when someone tries to review it a second time.
        success, result_message = update_approval_status(1, "Rejected")
        print("\nSecond Review Result:")
        print(success, result_message)

        queue = load_approval_queue()
        print("\nUpdated Approval Queue:")
        print(queue)


if __name__ == "__main__":
    main()