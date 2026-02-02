#!/usr/bin/env python3
import sys
import os
import subprocess
import hashlib
import pickle
from pathlib import Path

# Cache directory
CACHE_DIR = Path.home() / ".atlas_cache"
CACHE_DIR.mkdir(exist_ok=True)

def get_cache_path(atl_file):
    """Get cache file path for compiled Atlas code."""
    file_hash = hashlib.md5(atl_file.encode()).hexdigest()
    return CACHE_DIR / f"{file_hash}.pyc"

def is_cache_valid(atl_file, cache_file):
    """Check if cached version is newer than source."""
    if not cache_file.exists():
        return False
    return cache_file.stat().st_mtime > Path(atl_file).stat().st_mtime

def preprocess_atlas_fast(content):
    """Optimized Atlas preprocessing."""
    lines = content.split('\n')
    processed = []
    
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('--'):
            processed.append('#' + line[line.index('--') + 2:])
        elif stripped.startswith('install '):
            module = stripped[8:].strip()
            if module:
                processed.extend([
                    f"try: __import__('{module}')",
                    f"except ImportError: __import__('subprocess').run([__import__('sys').executable, '-m', 'pip', 'install', '{module}'], check=True)"
                ])
        else:
            processed.append(line)
    
    return '\n'.join(processed)

def compile_atlas(atl_file):
    """Compile Atlas file with caching."""
    cache_file = get_cache_path(atl_file)
    
    # Use cache if valid
    if is_cache_valid(atl_file, cache_file):
        with open(cache_file, 'rb') as f:
            return pickle.load(f)
    
    # Read and preprocess
    with open(atl_file, 'r') as f:
        content = f.read()
    
    processed = preprocess_atlas_fast(content)
    
    # Compile to bytecode for faster execution
    compiled = compile(processed, atl_file, 'exec', optimize=2)
    
    # Cache compiled bytecode
    with open(cache_file, 'wb') as f:
        pickle.dump(compiled, f)
    
    return compiled

def main():
    if len(sys.argv) != 2:
        print("Usage: atlas <file.atl>", file=sys.stderr)
        sys.exit(1)
    
    atl_file = sys.argv[1]
    
    if not os.path.exists(atl_file):
        print(f"Error: File '{atl_file}' not found", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Fast compilation with caching
        compiled_code = compile_atlas(atl_file)
        
        # Minimal execution environment
        exec_globals = {
            '__file__': os.path.abspath(atl_file),
            '__name__': '__main__'
        }
        
        # Import atlas functions only when needed (lazy loading)
        def lazy_import():
            try:
                import atlas
                return atlas.__dict__
            except ImportError:
                return {}
        
        # Add lazy loader to globals
        atlas_funcs = lazy_import()
        exec_globals.update(atlas_funcs)
        
        # Execute compiled bytecode
        exec(compiled_code, exec_globals)
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()