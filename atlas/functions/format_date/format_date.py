from datetime import datetime


def format_date(timestamp=None, format_str='%Y-%m-%d %H:%M:%S'):
    """Format timestamp as date string."""
    if timestamp is None:
        dt = datetime.now()
    else:
        dt = datetime.fromtimestamp(timestamp)
    return dt.strftime(format_str)