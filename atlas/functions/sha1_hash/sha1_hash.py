import hashlib


def sha1_hash(text):
    """Generate SHA1 hash of text."""
    return hashlib.sha1(text.encode()).hexdigest()