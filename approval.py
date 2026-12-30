import json
from pathlib import Path

APPROVAL_FILE = Path(__file__).parent / "data" / "approval_queue.json"


def load_approval_queue():
    """Read approval requests from the JSON file."""
    print("[FILE: approval.py] load_approval_queue() started")

    if not APPROVAL_FILE.exists():
        print("[APPROVAL] Queue file does not exist; starting with an empty queue")
        return []

    with open(APPROVAL_FILE, "r", encoding="utf-8") as file:
        queue = json.load(file)

    print("[APPROVAL] Queue loaded")
    return queue


def save_approval_queue(queue):
    """Write all approval requests to the JSON file."""
    print("[FILE: approval.py] save_approval_queue() started")

    with open(APPROVAL_FILE, "w", encoding="utf-8") as file:
        json.dump(queue, file, indent=4)

    print("[APPROVAL] Queue saved")


def submit_for_approval(customer_message, ai_response):
    """Add a new request to the queue for a person to review."""
    print("[FILE: approval.py] submit_for_approval() started")
    print("[APPROVAL] Preparing request for human review")

    queue = load_approval_queue()

    request = {
        "id": len(queue) + 1,
        "customer_message": customer_message,
        "ai_response": ai_response,
        "status": "Pending Approval"
    }

    queue.append(request)
    save_approval_queue(queue)

    print("[APPROVAL] Request submitted")
    return request


def update_approval_status(request_id, decision):
    """Approve or reject a request that has not been reviewed yet."""
    print("[FILE: approval.py] update_approval_status() started")

    allowed_decisions = ("Approved", "Rejected")
    if decision not in allowed_decisions:
        print("[APPROVAL] Update stopped: invalid decision")
        return False, "Invalid decision."

    queue = load_approval_queue()

    for request in queue:
        if request["id"] == request_id:
            if request["status"] != "Pending Approval":
                print("[APPROVAL] Update stopped: request was already reviewed")
                return False, "Request has already been reviewed."

            request["status"] = decision
            save_approval_queue(queue)

            print("[APPROVAL] Request review status updated")
            return True, f"Request {decision.lower()} successfully."

    print("[APPROVAL] Update stopped: request was not found")
    return False, "Request not found."