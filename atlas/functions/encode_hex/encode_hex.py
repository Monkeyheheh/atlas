def encode_hex(text: str) -> str:
    """Convert text to Base16 / hexadecimal."""
    return text.encode("utf-8").hex()