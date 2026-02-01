import gzip
import base64


def compress_text(text):
    """Compress text using gzip and return base64 encoded."""
    compressed = gzip.compress(text.encode('utf-8'))
    return base64.b64encode(compressed).decode('ascii')