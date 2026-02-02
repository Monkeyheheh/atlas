try:
    import bcrypt
    def bcrypt_hash(password):
        """Generate bcrypt hash of password."""
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
except ImportError:
    def bcrypt_hash(password):
        return "Error: bcrypt not installed"