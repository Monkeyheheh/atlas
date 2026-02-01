# Constants for security parameters
SALT_SIZE: int = 16  # 16 bytes for salt provides sufficient uniqueness and resistance to rainbow table attacks
NONCE_SIZE: int = 12  # 12 bytes for GCM nonce, as recommended by NIST
DEFAULT_TIME_COST: int = 2  # Argon2 time cost; higher values increase computational cost, deterring brute-force attacks
DEFAULT_MEMORY_COST: int = 102400  # 100 MiB; memory-hard function resists GPU/ASIC attacks
DEFAULT_PARALLELISM: int = 8  # Parallelism for Argon2; balances security and performance