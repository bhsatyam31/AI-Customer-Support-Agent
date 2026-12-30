
from pii import detect_and_mask_pii, restore_pii


def main():
    """Demonstrate masking and restoring sample personal information."""
    message = "My email is test@gmail.com and my phone is +91 9876543210."
    masked_text, pii_map = detect_and_mask_pii(message)

    print("Original:", message)
    print("Masked:", masked_text)
    print("PII Map:", pii_map)

    llm_response = "We will send updates to [EMAIL_1]."
    restored_text = restore_pii(llm_response, pii_map)
    print("Restored:", restored_text)
if __name__ == "__main__":
    main()