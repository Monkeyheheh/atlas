import os


def set_env(key, value):
    """Set environment variable."""
    os.environ[key] = str(value)