
from agents.triage_agent import classify_issue
from agents.knowledge_agent import search_policy


EVALUATION_CASES = [
    {
        "message": "My product arrived damaged. Can I return it?",
        "expected_category": "Damaged Product",
        "expected_policy": "Products damaged by the customer are not eligible for return."
    },
    {
        "message": "How long does a refund take?",
        "expected_category": "Refund",
        "expected_policy": "Refunds are processed within 5-7 business days after the returned product is inspected."
    },
    {
        "message": "Can I return an unused product?",
        "expected_category": "Return",
        "expected_policy": "Customers can return eligible products within 30 days of delivery."
    }
]


def main():
    """Run each sample case and report category and policy accuracy."""
    print("========== EVALUATION STARTED ==========")
    print("[FILE: eval.py] main() started")

    correct_categories = 0
    correct_policies = 0

    for case_number, test_case in enumerate(EVALUATION_CASES, start=1):
        print(f"[EVAL] Starting case {case_number}")
        customer_message = test_case["message"]

        print("[EVAL] Running issue classification")
        predicted_category = classify_issue(customer_message)

        print("[EVAL] Retrieving policy information")
        retrieved_policy = search_policy(customer_message)

        category_is_correct = (
            predicted_category == test_case["expected_category"]
        )
        policy_is_correct = retrieved_policy == test_case["expected_policy"]

        correct_categories += category_is_correct
        correct_policies += policy_is_correct

        print("\nCustomer Message:", customer_message)
        print("Category:", predicted_category, "| Correct:", category_is_correct)
        print("Policy:", retrieved_policy, "| Correct:", policy_is_correct)

    total_cases = len(EVALUATION_CASES)
    category_accuracy = correct_categories / total_cases * 100
    policy_accuracy = correct_policies / total_cases * 100

    print("\n--- Evaluation Summary ---")
    print("Category Accuracy:", round(category_accuracy, 2), "%")
    print("Policy Accuracy:", round(policy_accuracy, 2), "%")
    print("========== EVALUATION COMPLETED ==========")


if __name__ == "__main__":
    main()
