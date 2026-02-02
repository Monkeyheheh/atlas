from urllib.parse import quote


def url_encode(text):
    """URL encode text."""
    return quote(text)