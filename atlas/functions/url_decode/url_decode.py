from urllib.parse import unquote


def url_decode(encoded_text):
    """URL decode text."""
    return unquote(encoded_text)