import hashlib


def md5_hash(text):
    """Generate MD5 hash of text."""
    return hashlib.md5(text.encode()).hexdigest()