def decode_hex(hex_text: str) -> str:
    """Convert Base16 / hexadecimal back to text."""
    try:
        return bytes.fromhex(hex_text).decode("utf-8")
    except ValueError as e:
        raise ValueError(f"Invalid hexadecimal format: {e}") from e