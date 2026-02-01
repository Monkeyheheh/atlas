import shutil


def disk_usage(path='.'):
    """Get disk usage statistics for path."""
    total, used, free = shutil.disk_usage(path)
    return {
        'total': total,
        'used': used,
        'free': free,
        'percent_used': (used / total) * 100
    }