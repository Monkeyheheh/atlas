import gzip
import base64


def decompress_text(compressed_text):
    """Decompress base64 encoded gzip text."""
    compressed = base64.b64decode(compressed_text.encode('ascii'))
    return gzip.decompress(compressed).decode('utf-8')