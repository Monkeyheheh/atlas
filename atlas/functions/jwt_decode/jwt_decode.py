try:
    import jwt
    def jwt_decode(token, secret):
        """Decode JWT token."""
        return jwt.decode(token, secret, algorithms=['HS256'])
except ImportError:
    def jwt_decode(token, secret):
        return "Error: PyJWT not installed"