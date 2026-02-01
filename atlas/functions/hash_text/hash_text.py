import hashlib


def hash_text(text, algorithm='sha256'):
    """Hash text using specified algorithm."""
    hasher = hashlib.new(algorithm)
    hasher.update(text.encode('utf-8'))
    return hasher.hexdigest()