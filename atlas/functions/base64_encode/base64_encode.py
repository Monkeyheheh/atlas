import base64


def base64_encode(text):
    """Encode text to base64."""
    return base64.b64encode(text.encode()).decode()