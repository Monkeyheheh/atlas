import configparser


def ini_write(data, filepath):
    """Write data to INI file."""
    config = configparser.ConfigParser()
    for section, values in data.items():
        config[section] = values
    with open(filepath, 'w') as f:
        config.write(f)