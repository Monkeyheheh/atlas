import csv


def csv_read(filepath):
    """Read CSV file and return list of dictionaries."""
    with open(filepath, 'r') as f:
        return list(csv.DictReader(f))