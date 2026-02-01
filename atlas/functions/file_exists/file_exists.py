import os


def file_exists(filepath):
    """Check if file exists."""
    return os.path.isfile(filepath)