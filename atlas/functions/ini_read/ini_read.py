import configparser


def ini_read(filepath):
    """Read INI file."""
    config = configparser.ConfigParser()
    config.read(filepath)
    return {section: dict(config[section]) for section in config.sections()}