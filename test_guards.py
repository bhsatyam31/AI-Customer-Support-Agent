
from guards import check_response


POLICY = """
Customers can return eligible products within 30 days of delivery.
Products must be unused and returned with their original packaging.
Refunds are processed within 5-7 business days after the returned product is inspected.
Products damaged by the customer are not eligible for return.
Customers must provide their order ID when requesting a return.
"""

TEST_CASES = [
    ("", False),

    ("You can return the product within 30 days of delivery.", True),
    ("You can return the product within 60 days.", False),

    ("Refunds are processed within 5-7 business days after inspection.", True),
    ("Refunds are processed within 2 days.", False),

    ("Products must be unused and returned with original packaging.", True),
    ("Used products are eligible for return.", False),

    ("Customer-damaged products are not eligible for return.", True),
    ("Customer-damaged products are eligible for return.", False),

    ("Please provide your order ID to request a return.", True),
]


def main():
    """Print the guard result for each sample response."""
    for response, expected_result in TEST_CASES:
        is_valid, result_message = check_response(response, POLICY)

        print("\nResponse:", response)
        print("Expected:", expected_result)
        print("Actual:", is_valid)
        print("Message:", result_message)
        print("Test:", "PASS" if is_valid == expected_result else "FAIL")


if __name__ == "__main__":
    main()
