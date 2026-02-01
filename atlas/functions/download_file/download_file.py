import requests


def download_file(url, filepath):
    """Download file from URL."""
    response = requests.get(url)
    with open(filepath, 'wb') as f:
        f.write(response.content)