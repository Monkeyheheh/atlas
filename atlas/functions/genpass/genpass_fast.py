import secrets
import string

_chars = string.ascii_letters + string.digits + string.punctuation

def genpass(length=12):
    return ''.join(secrets.choice(_chars) for _ in range(length))