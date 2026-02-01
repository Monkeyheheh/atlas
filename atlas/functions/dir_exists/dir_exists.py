import os


def dir_exists(dirpath):
    """Check if directory exists."""
    return os.path.isdir(dirpath)