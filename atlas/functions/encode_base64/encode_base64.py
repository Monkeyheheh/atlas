import base64


def encode_base64(text: str) -> str:
    """Encode text to Base64."""
    return base64.b64encode(text.encode("utf-8")).decode("utf-8")