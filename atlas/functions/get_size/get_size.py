import os


def get_size(filepath):
    """Get file size in bytes."""
    return os.path.getsize(filepath)