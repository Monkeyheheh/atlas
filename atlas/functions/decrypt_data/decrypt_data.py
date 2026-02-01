import base64
from typing import Optional
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from atlas.constants.constants import SALT_SIZE, NONCE_SIZE, DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.functions._derive_key._derive_key import _derive_key
from atlas.exceptions.DecryptionError import DecryptionError


def decrypt_data(encrypted_data: str, password: str, aad: Optional[bytes] = None, time_cost: int = DEFAULT_TIME_COST, memory_cost: int = DEFAULT_MEMORY_COST, parallelism: int = DEFAULT_PARALLELISM) -> bytes:
    """
    Decrypts base64-encoded encrypted data using AES-256-GCM.
    Verifies integrity via GCM authentication tag; fails if data is tampered or password is wrong.
    Returns plaintext bytes.
    """
    # Input validation
    if not isinstance(encrypted_data, str) or len(encrypted_data) == 0:
        raise ValueError("Encrypted data must be non-empty string")
    if not isinstance(password, str) or len(password) == 0:
        raise ValueError("Password must be non-empty string")
    
    key = None
    try:
        # Decode base64 encrypted data
        data = base64.b64decode(encrypted_data)

        # Validate minimum data length (salt + nonce + minimum ciphertext + GCM tag)
        min_length = SALT_SIZE + NONCE_SIZE + 16  # +16 for GCM authentication tag
        if len(data) < min_length:
            raise ValueError(f"Encrypted data too short: {len(data)} < {min_length}")

        # Extract components from encrypted data
        salt = data[:SALT_SIZE]
        nonce = data[SALT_SIZE : SALT_SIZE + NONCE_SIZE]
        ciphertext = data[SALT_SIZE + NONCE_SIZE :]

        # Derive decryption key using same parameters
        key = _derive_key(password, salt, time_cost, memory_cost, parallelism)
        
        # Initialize AES-GCM cipher
        aes = AESGCM(key)

        # Perform authenticated decryption
        plaintext = aes.decrypt(nonce, ciphertext, aad)

        return plaintext
        
    except InvalidTag:
        raise DecryptionError("Decryption failed: Invalid password or corrupted data.")
    except (ValueError, TypeError) as e:
        raise DecryptionError(f"Invalid data format: {e}") from e
    except Exception as e:
        raise DecryptionError("Decryption failed.") from e
    finally:
        # Secure memory cleanup (limited in Python due to GC)
        if key:
            del key