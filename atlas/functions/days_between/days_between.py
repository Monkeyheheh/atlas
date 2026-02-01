from datetime import datetime


def days_between(date1, date2):
    """Calculate days between two dates (YYYY-MM-DD format)."""
    d1 = datetime.strptime(date1, '%Y-%m-%d')
    d2 = datetime.strptime(date2, '%Y-%m-%d')
    return abs((d2 - d1).days)