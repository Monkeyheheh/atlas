from atlas.functions.decrypt_data.decrypt_data import decrypt_data


def decrypt(encrypted: str, password: str) -> str:
    """
    Simple function to decrypt base64-encoded encrypted data with a password.
    Returns the decrypted text string.
    """
    try:
        result = decrypt_data(encrypted, password).decode("utf-8")
        del password  # Wipe password from memory
        return result
    except:
        del password  # Ensure wipe even on error
        raise