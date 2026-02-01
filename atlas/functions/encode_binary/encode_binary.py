def encode_binary(text: str) -> str:
    """Convert text to binary (8-bit ASCII)."""
    return ' '.join(format(ord(char), '08b') for char in text)