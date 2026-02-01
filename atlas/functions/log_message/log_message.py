import logging
from datetime import datetime


def log_message(message, level='INFO', logfile='atlas.log'):
    """Log message to file with timestamp."""
    logging.basicConfig(filename=logfile, level=logging.INFO, 
                       format='%(asctime)s - %(levelname)s - %(message)s')
    getattr(logging, level.lower())(message)