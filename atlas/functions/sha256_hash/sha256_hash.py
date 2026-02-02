import hashlib


def sha256_hash(text):
    """Generate SHA256 hash of text."""
    return hashlib.sha256(text.encode()).hexdigest()