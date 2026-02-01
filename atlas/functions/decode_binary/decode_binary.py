def decode_binary(binary: str) -> str:
    """Convert binary (space-separated) back to text."""
    try:
        chars = binary.split()
        return ''.join(chr(int(b, 2)) for b in chars)
    except ValueError as e:
        raise ValueError(f"Invalid binary format: {e}") from e