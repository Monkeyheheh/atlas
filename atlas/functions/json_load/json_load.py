import json


def json_load(filepath):
    """Load JSON from file."""
    with open(filepath, 'r') as f:
        return json.load(f)