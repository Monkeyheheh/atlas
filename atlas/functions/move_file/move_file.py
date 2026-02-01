import shutil


def move_file(src, dst):
    """Move file from source to destination."""
    shutil.move(src, dst)