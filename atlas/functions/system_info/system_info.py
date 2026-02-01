import platform
import os


def system_info():
    """Get system information."""
    return {
        'system': platform.system(),
        'release': platform.release(),
        'version': platform.version(),
        'machine': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version(),
        'current_user': os.getlogin() if hasattr(os, 'getlogin') else 'unknown'
    }