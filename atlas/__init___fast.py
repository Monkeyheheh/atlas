# Atlas Runtime - Optimized with Lazy Loading
import sys
from pathlib import Path

# Lazy loading cache
_function_cache = {}
_atlas_dir = Path(__file__).parent

def __getattr__(name):
    """Lazy load functions only when accessed."""
    if name in _function_cache:
        return _function_cache[name]
    
    # Try to import function
    try:
        if name in ['show', 'readfile', 'writefile', 'genpass', 'encrypt', 'decrypt']:
            module = __import__(f'atlas.functions.{name}.{name}', fromlist=[name])
            func = getattr(module, name)
            _function_cache[name] = func
            return func
    except ImportError:
        pass
    
    # Import constants
    if name in ['SALT_SIZE', 'NONCE_SIZE', 'DEFAULT_TIME_COST', 'DEFAULT_MEMORY_COST', 'DEFAULT_PARALLELISM']:
        try:
            from .constants.constants import *
            return globals()[name]
        except ImportError:
            pass
    
    raise AttributeError(f"module 'atlas' has no attribute '{name}'")

# Pre-load only essential functions
from .functions.show.show import show
from .functions.genpass.genpass import genpass

# Essential constants
SALT_SIZE = 16
NONCE_SIZE = 12
DEFAULT_TIME_COST = 2
DEFAULT_MEMORY_COST = 102400
DEFAULT_PARALLELISM = 8

# Status
status = "OPTIMIZED"