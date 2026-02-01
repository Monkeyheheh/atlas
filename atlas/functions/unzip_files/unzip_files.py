import zipfile


def unzip_files(zip_path, extract_to='.'):
    """Extract ZIP archive to specified directory."""
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(extract_to)