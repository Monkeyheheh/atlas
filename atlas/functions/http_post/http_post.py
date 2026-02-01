import requests


def http_post(url, data=None, headers=None):
    """Make HTTP POST request."""
    response = requests.post(url, data=data, headers=headers or {})
    return response.text