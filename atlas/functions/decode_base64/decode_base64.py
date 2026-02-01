import base64


def decode_base64(encoded_text: str) -> str:
    """Decode Base64 back to text."""
    try:
        return base64.b64decode(encoded_text.encode("utf-8")).decode("utf-8")
    except Exception as e:
        raise ValueError(f"Invalid Base64 format: {e}") from e