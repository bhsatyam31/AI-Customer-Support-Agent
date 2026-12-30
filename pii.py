
import re


def detect_and_mask_pii(text):
    """Replace email addresses and phone numbers with placeholders.

    Return the masked text and a mapping that can later restore the originals.
    """
    pii_map = {}

    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    def replace_email(match):
        original = match.group(0)
        placeholder = f"[EMAIL_{len(pii_map) + 1}]"
        pii_map[placeholder] = original
        return placeholder

    text = re.sub(email_pattern, replace_email, text)

    # This pattern supports basic international and Indian phone number forms.
    phone_pattern = r"(?<!\w)(?:\+?\d[\d\s()-]{7,}\d)(?!\w)"

    def replace_phone(match):
        original = match.group(0)
        placeholder = f"[PHONE_{len(pii_map) + 1}]"
        pii_map[placeholder] = original
        return placeholder

    text = re.sub(phone_pattern, replace_phone, text)

    return text, pii_map


def restore_pii(text, pii_map):
    """Restore original PII values using the placeholder mapping."""
    for placeholder, original_value in pii_map.items():
        text = text.replace(placeholder, original_value)

    return text
