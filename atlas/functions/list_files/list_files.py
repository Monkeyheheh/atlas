import os


def list_files(directory='.', extension=None):
    """List files in directory, optionally filter by extension."""
    files = []
    for file in os.listdir(directory):
        filepath = os.path.join(directory, file)
        if os.path.isfile(filepath):
            if extension is None or file.endswith(extension):
                files.append(file)
    return files