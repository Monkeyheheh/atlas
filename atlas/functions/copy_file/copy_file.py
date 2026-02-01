import shutil


def copy_file(src, dst):
    """Copy file from source to destination."""
    shutil.copy2(src, dst)