from argon2 import low_level
from atlas.constants.constants import DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.exceptions.EncryptionError import EncryptionError


def _derive_key(password: str, salt: bytes, time_cost: int = DEFAULT_TIME_COST, memory_cost: int = DEFAULT_MEMORY_COST, parallelism: int = DEFAULT_PARALLELISM) -> bytes:
    """
    Derives a 32-byte (256-bit) AES-256 key from password and salt using Argon2.
    Argon2 is used for its resistance to GPU attacks, side-channel attacks, and trade-off attacks due to its memory-hard nature,
    making it more secure than PBKDF2 for password-based key derivation in industrial/military contexts.
    """
    # Validate security parameters
    if time_cost < 1:
        raise ValueError("Time cost must be at least 1 for security.")
    if memory_cost < 1024:
        raise ValueError("Memory cost must be at least 1024 KiB for security.")
    if parallelism < 1:
        raise ValueError("Parallelism must be at least 1.")
    
    try:
        # Derive key using Argon2id for maximum security
        key = low_level.hash_secret_raw(
            secret=password.encode("utf-8"),
            salt=salt,
            hash_len=32,  # 256-bit key for AES-256
            type=low_level.Type.ID,  # Argon2id variant, recommended for password hashing
            time_cost=time_cost,
            memory_cost=memory_cost,
            parallelism=parallelism,
        )
        return key
    except Exception as e:
        raise EncryptionError("Key derivation failed") from e
    finally:
        # Attempt to clear password from memory (limited in Python due to GC)
        del password