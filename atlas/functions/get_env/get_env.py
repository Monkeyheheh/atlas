import os


def get_env(key, default=None):
    """Get environment variable value."""
    return os.environ.get(key, default)