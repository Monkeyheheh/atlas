try:
    import jwt
    def jwt_encode(payload, secret):
        """Encode JWT token."""
        return jwt.encode(payload, secret, algorithm='HS256')
except ImportError:
    def jwt_encode(payload, secret):
        return "Error: PyJWT not installed"