import argparse
import base64
import getpass
import logging
import sys
from pathlib import Path
from atlas.constants.constants import DEFAULT_TIME_COST, DEFAULT_MEMORY_COST, DEFAULT_PARALLELISM
from atlas.functions.setup_logging.setup_logging import setup_logging
from atlas.functions.encrypt_data.encrypt_data import encrypt_data
from atlas.functions.decrypt_data.decrypt_data import decrypt_data
from atlas.functions.encrypt_file.encrypt_file import encrypt_file
from atlas.functions.decrypt_file.decrypt_file import decrypt_file
from atlas.exceptions.EncryptionError import EncryptionError
from atlas.exceptions.DecryptionError import DecryptionError


def cli() -> None:
    """Enhanced CLI entry point with comprehensive argument parsing and validation."""
    parser = argparse.ArgumentParser(
        description="Military-Grade AES-256-GCM Encryption/Decryption Tool with Argon2",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Security Features:
  • AES-256-GCM authenticated encryption
  • Argon2id key derivation (OWASP recommended)
  • Cryptographically secure random generation
  • Memory wiping and secure deletion
  • Comprehensive input validation"""
    )
    
    # Enhanced argument validation with bounds checking
    parser.add_argument("--time-cost", type=int, default=DEFAULT_TIME_COST, 
                       help=f"Argon2 time cost (default: {DEFAULT_TIME_COST}, range: 1-10)")
    parser.add_argument("--memory-cost", type=int, default=DEFAULT_MEMORY_COST, 
                       help=f"Argon2 memory cost in KiB (default: {DEFAULT_MEMORY_COST})")
    parser.add_argument("--parallelism", type=int, default=DEFAULT_PARALLELISM, 
                       help=f"Argon2 parallelism (default: {DEFAULT_PARALLELISM}, range: 1-16)")
    parser.add_argument("--log-level", default="INFO", 
                       choices=["DEBUG", "INFO", "WARNING", "ERROR"], 
                       help="Logging verbosity level")
    parser.add_argument("--version", action="version", version="OblivX Crypto v2.0")
    
    subparsers = parser.add_subparsers(dest="command", required=True, 
                                      help="Available cryptographic operations")
    
    # Message encryption/decryption commands
    msg_enc = subparsers.add_parser("encrypt-message", help="Encrypt a text message")
    msg_enc.add_argument("message", help="Message to encrypt")
    msg_enc.add_argument("--aad", help="Additional authenticated data (base64-encoded)")
    
    msg_dec = subparsers.add_parser("decrypt-message", help="Decrypt a text message")
    msg_dec.add_argument("encrypted", help="Encrypted message (base64-encoded)")
    msg_dec.add_argument("--aad", help="Additional authenticated data (base64-encoded)")
    
    # File encryption/decryption commands
    file_enc = subparsers.add_parser("encrypt-file", help="Encrypt a file (binary-safe)")
    file_enc.add_argument("input", type=Path, help="Input file path")
    file_enc.add_argument("output", type=Path, help="Output encrypted file path")
    file_enc.add_argument("--aad", help="Additional authenticated data (base64-encoded)")
    
    file_dec = subparsers.add_parser("decrypt-file", help="Decrypt a file (binary-safe)")
    file_dec.add_argument("input", type=Path, help="Input encrypted file path")
    file_dec.add_argument("output", type=Path, help="Output decrypted file path")
    file_dec.add_argument("--aad", help="Additional authenticated data (base64-encoded)")
    
    args = parser.parse_args()
    
    # Validate Argon2 parameters for security
    if not (1 <= args.time_cost <= 10):
        parser.error("Time cost must be between 1 and 10 for security")
    if not (1024 <= args.memory_cost <= 1048576):  # 1KB to 1GB
        parser.error("Memory cost must be between 1024 and 1048576 KiB")
    if not (1 <= args.parallelism <= 16):
        parser.error("Parallelism must be between 1 and 16")
    
    # Configure logging with security considerations
    setup_logging(args.log_level)
    
    # Secure password input with validation
    password = getpass.getpass("Enter password (will not echo): ")
    if len(password) == 0:
        logging.error("Password cannot be empty")
        sys.exit(1)
    
    # Process additional authenticated data if provided
    aad_bytes = None
    if hasattr(args, 'aad') and args.aad:
        try:
            aad_bytes = base64.b64decode(args.aad)
        except Exception as e:
            logging.error(f"Invalid AAD format: must be valid base64 - {e}")
            sys.exit(1)
    
    try:
        # Execute the requested cryptographic operation
        if args.command == "encrypt-message":
            result = encrypt_data(args.message.encode("utf-8"), password, aad_bytes,
                                args.time_cost, args.memory_cost, args.parallelism)
            print(result)
            
        elif args.command == "decrypt-message":
            result = decrypt_data(args.encrypted, password, aad_bytes,
                                args.time_cost, args.memory_cost, args.parallelism)
            print(result.decode("utf-8"))
            
        elif args.command == "encrypt-file":
            encrypt_file(args.input, args.output, password, aad_bytes,
                        args.time_cost, args.memory_cost, args.parallelism)
            print(f"✓ File encrypted successfully: {args.output}")
            
        elif args.command == "decrypt-file":
            decrypt_file(args.input, args.output, password, aad_bytes,
                        args.time_cost, args.memory_cost, args.parallelism)
            print(f"✓ File decrypted successfully: {args.output}")
            
    except (EncryptionError, DecryptionError) as e:
        logging.error(f"Cryptographic operation failed: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        logging.info("Operation cancelled by user")
        sys.exit(130)
    except Exception as e:
        logging.error(f"Unexpected error occurred: {type(e).__name__}")
        sys.exit(1)
    finally:
        # Secure cleanup of sensitive data
        del password