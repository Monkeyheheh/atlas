import logging
from pathlib import Path
from typing import Optional
from atlas.constants.constants import DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.functions.decrypt_data.decrypt_data import decrypt_data
from atlas.exceptions.DecryptionError import DecryptionError


def decrypt_file(input_path: Path, output_path: Path, password: str, aad: Optional[bytes] = None, time_cost: int = DEFAULT_TIME_COST, memory_cost: int = DEFAULT_MEMORY_COST, parallelism: int = DEFAULT_PARALLELISM) -> None:
    """
    Decrypts a file (binary-safe) using AES-GCM and writes decrypted bytes to output file.
    Reads base64 text, decrypts to bytes, ensuring binary files are restored correctly.
    """
    encrypted_data = None
    plaintext = None
    try:
        # Validate input file exists and is readable
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        if not input_path.is_file():
            raise ValueError(f"Input path is not a file: {input_path}")
        
        # Check file is not empty
        file_size = input_path.stat().st_size
        if file_size == 0:
            raise ValueError("Cannot decrypt empty file")
        
        # Read encrypted data as text (base64)
        encrypted_data = input_path.read_text(encoding='ascii')
        
        # Decrypt file data
        plaintext = decrypt_data(encrypted_data, password, aad, time_cost, memory_cost, parallelism)
        
        # Atomic write to prevent corruption
        temp_path = output_path.with_suffix(output_path.suffix + '.tmp')
        temp_path.write_bytes(plaintext)
        temp_path.replace(output_path)
        
        logging.info(f"File decrypted successfully: {input_path} -> {output_path} ({len(plaintext)} bytes)")
        
    except Exception as e:
        raise DecryptionError(f"File decryption failed: {e}") from e
    finally:
        # Clear sensitive data from memory
        if encrypted_data:
            del encrypted_data
        if plaintext:
            del plaintext