import json


def json_save(data, filepath):
    """Save data as JSON to file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)