import string
import secrets


def genpass(length=12):
    """Generate cryptographically secure random password."""
    # Use secrets module for cryptographic randomness instead of random
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate secure random password using secrets.choice
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password