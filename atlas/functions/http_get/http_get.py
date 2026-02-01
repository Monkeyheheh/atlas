import requests


def http_get(url, headers=None):
    """Make HTTP GET request."""
    response = requests.get(url, headers=headers or {})
    return response.text