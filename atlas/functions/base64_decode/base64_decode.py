import base64


def base64_decode(encoded_text):
    """Decode base64 to text."""
    return base64.b64decode(encoded_text.encode()).decode()