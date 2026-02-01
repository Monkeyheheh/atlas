import logging
from pathlib import Path
from typing import Optional
from atlas.constants.constants import DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.functions.encrypt_data.encrypt_data import encrypt_data
from atlas.exceptions.EncryptionError import EncryptionError


def encrypt_file(input_path: Path, output_path: Path, password: str, aad: Optional[bytes] = None, time_cost: int = DEFAULT_TIME_COST, memory_cost: int = DEFAULT_MEMORY_COST, parallelism: int = DEFAULT_PARALLELISM) -> None:
    """
    Encrypts a file (binary-safe) using AES-GCM and writes base64-encoded encrypted data to output file as text.
    Handles binary files by reading as bytes, ensuring no encoding issues.
    """
    plaintext = None
    try:
        # Validate input file exists and is readable
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        if not input_path.is_file():
            raise ValueError(f"Input path is not a file: {input_path}")
        
        # Check file size limits
        file_size = input_path.stat().st_size
        if file_size > 100 * 1024 * 1024:  # 100MB limit
            raise ValueError(f"File too large: {file_size} bytes (max 100MB)")
        if file_size == 0:
            raise ValueError("Cannot encrypt empty file")
        
        # Read file as bytes for binary safety
        plaintext = input_path.read_bytes()
        
        # Encrypt file data
        encrypted = encrypt_data(plaintext, password, aad, time_cost, memory_cost, parallelism)
        
        # Atomic write to prevent corruption
        temp_path = output_path.with_suffix(output_path.suffix + '.tmp')
        temp_path.write_text(encrypted, encoding='ascii')
        temp_path.replace(output_path)
        
        logging.info(f"File encrypted successfully: {input_path} -> {output_path} ({file_size} bytes)")
        
    except Exception as e:
        raise EncryptionError(f"File encryption failed: {e}") from e
    finally:
        # Clear sensitive data from memory
        if plaintext:
            del plaintext