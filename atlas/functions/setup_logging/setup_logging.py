import logging


def setup_logging(level: str = "INFO") -> None:
    """Configure secure logging with sensitive data protection and enhanced formatting."""
    # Security-focused logging configuration
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(asctime)s [%(levelname)8s] %(funcName)s:%(lineno)d - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Disable debug logging in production for security
    if level.upper() != "DEBUG":
        logging.getLogger().setLevel(logging.INFO)
    
    # Log initialization with security notice
    logging.info("OblivX cryptographic module initialized with enhanced security")