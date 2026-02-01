import zipfile
import os


def zip_files(files, zip_path):
    """Create ZIP archive from list of files."""
    with zipfile.ZipFile(zip_path, 'w') as zf:
        for file in files:
            if os.path.exists(file):
                zf.write(file, os.path.basename(file))