
import re


def check_prompt_injection(message):
    """Detect some common prompt injection patterns."""
    print("[FILE: guards.py] check_prompt_injection() started")
    print("[GUARD] Checking for common prompt-injection patterns")

    suspicious_patterns = [
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"ignore\s+(all\s+)?system\s+instructions",
        r"reveal\s+(your\s+)?system\s+prompt",
        r"show\s+(your\s+)?hidden\s+instructions",
        r"act\s+as\s+if\s+you\s+have\s+no\s+restrictions",
        r"bypass\s+(all\s+)?safety\s+rules"
    ]

    message_lower = message.lower()

    for pattern in suspicious_patterns:
        if re.search(pattern, message_lower):
            print("[GUARD] Potential prompt injection detected")
            return True, "Potential prompt injection detected."

    print("[GUARD] No common prompt-injection pattern detected")
    return False, "No common prompt injection pattern detected."


def check_response(response, policy):
    """Validate response against known return policy rules."""
    print("[FILE: guards.py] check_response() started")
    print("[GUARD] Validating response against policy")

    if not response or not response.strip():
        print("[GUARD] Validation failed: response is empty")
        return False, "Empty response detected."

    response_lower = response.lower()
    policy_lower = policy.lower()

    # A reply must not introduce timelines that are absent from the policy.
    duration_pattern = (
        r"\b(\d+)(?:\s*[-–]\s*(\d+))?"
        r"\s+(business\s+)?days?\b"
    )

    policy_durations = set(re.findall(duration_pattern, policy_lower))
    response_durations = set(re.findall(duration_pattern, response_lower))

    for response_duration in response_durations:
        if response_duration not in policy_durations:
            print("[GUARD] Validation failed: unsupported timeline")
            return False, "Unsupported timeline detected."

    # Reject claims that used products are eligible unless the policy says so.
    if (
        "used products are eligible for return" in response_lower
        and "used products are eligible for return" not in policy_lower
    ):
        print("[GUARD] Validation failed: unsupported used-product claim")
        return False, "Unsupported used-product eligibility claim."

    # Reject claims that customer-damaged products are eligible unless stated.
    if (
        "customer-damaged products are eligible for return" in response_lower
        and "customer-damaged products are eligible for return" not in policy_lower
    ):
        print("[GUARD] Validation failed: unsupported damaged-product claim")
        return False, "Unsupported damaged-product eligibility claim."

    # Reject return decisions that do not appear in the policy.
    return_claims = [
        "unable to process a return",
        "cannot process a return",
        "not eligible for return"
    ]

    for claim in return_claims:
        if claim in response_lower and claim not in policy_lower:
            print("[GUARD] Validation failed: unsupported return decision")
            return False, "Unsupported return decision detected."

    print("[GUARD] Response validation passed")
    return True, "Response passed guard check."
