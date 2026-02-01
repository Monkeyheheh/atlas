import json


def validate_json(json_string):
    """Validate if string is valid JSON."""
    try:
        json.loads(json_string)
        return True
    except json.JSONDecodeError:
        return False