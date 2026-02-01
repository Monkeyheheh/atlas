import os


def delete_file(filepath):
    """Delete file if it exists."""
    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False