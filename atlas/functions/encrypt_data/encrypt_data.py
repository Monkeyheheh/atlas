import base64
import secrets
from typing import Optional
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from atlas.constants.constants import SALT_SIZE, NONCE_SIZE, DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.functions._derive_key._derive_key import _derive_key
from atlas.exceptions.EncryptionError import EncryptionError


def encrypt_data(plaintext: bytes, password: str, aad: Optional[bytes] = None, time_cost: int = DEFAULT_TIME_COST, memory_cost: int = DEFAULT_MEMORY_COST, parallelism: int = DEFAULT_PARALLELISM) -> str:
    """
    Encrypts plaintext bytes using AES-256-GCM with a key derived from password via Argon2.
    AES-256 provides strong encryption against brute-force attacks.
    GCM mode offers authenticated encryption, detecting any tampering.
    Random salt and nonce prevent replay attacks and ensure uniqueness.
    Optional AAD ensures integrity of associated data without encrypting it.
    Returns base64-encoded encrypted data for safe text-based storage/transmission.
    """
    # Input validation
    if not isinstance(plaintext, bytes):
        raise ValueError("Plaintext must be bytes")
    if not isinstance(password, str) or len(password) == 0:
        raise ValueError("Password must be non-empty string")
    if len(plaintext) > 100 * 1024 * 1024:  # 100MB limit
        raise ValueError("Plaintext too large (max 100MB)")
    
    key = None
    try:
        # Generate cryptographically secure random values
        salt = secrets.token_bytes(SALT_SIZE)  # Cryptographically secure random salt
        nonce = secrets.token_bytes(NONCE_SIZE)  # Unique nonce per encryption

        # Derive encryption key using Argon2
        key = _derive_key(password, salt, time_cost, memory_cost, parallelism)
        
        # Initialize AES-GCM cipher
        aes = AESGCM(key)

        # Perform authenticated encryption
        ciphertext = aes.encrypt(nonce, plaintext, aad)

        # Format: salt || nonce || ciphertext; base64 encoding ensures safe handling as text
        encrypted_data = salt + nonce + ciphertext
        return base64.b64encode(encrypted_data).decode("ascii")
        
    except Exception as e:
        raise EncryptionError("Encryption failed.") from e
    finally:
        # Secure memory cleanup (limited in Python due to GC)
        if key:
            del key