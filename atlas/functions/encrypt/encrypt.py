from atlas.functions.encrypt_data.encrypt_data import encrypt_data


def encrypt(text: str, password: str) -> str:
    """
    Simple function to encrypt a text string with a password.
    Returns base64-encoded encrypted data.
    """
    try:
        result = encrypt_data(text.encode("utf-8"), password)
        del password  # Wipe password from memory
        return result
    except:
        del password  # Ensure wipe even on error
        raise