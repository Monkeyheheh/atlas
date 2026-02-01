#!/usr/bin/env python3
import sys
import subprocess
import os
from pathlib import Path

def preprocess_atlas(content):
    """Preprocess Atlas syntax to Python."""
    lines = content.splitlines()
    processed_lines = []
    
    for line in lines:
        stripped = line.strip()
        
        # Handle Atlas comments (-- to #)
        if stripped.startswith('--'):
            processed_lines.append(line.replace('--', '#', 1))
        # Handle install keyword
        elif stripped.startswith('install '):
            module_name = stripped[8:].strip()
            if module_name:
                # Generate Python code to install module if needed
                install_code = f"""
try:
    __import__('{module_name}')
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', '{module_name}'])
"""
                processed_lines.extend(install_code.strip().split('\n'))
        else:
            processed_lines.append(line)
    
    return '\n'.join(processed_lines)

def main():
    if len(sys.argv) != 2:
        print("Usage: python atlas/atlas.py <file.atl>", file=sys.stderr)
        sys.exit(1)
    
    atl_file = sys.argv[1]
    
    if not os.path.exists(atl_file):
        print(f"Error: File '{atl_file}' not found", file=sys.stderr)
        sys.exit(1)
    
    if not atl_file.endswith('.atl'):
        print(f"Error: File must have .atl extension", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Read Atlas source file
        with open(atl_file, 'r') as f:
            atlas_content = f.read()
        
        # Preprocess Atlas syntax
        python_content = preprocess_atlas(atlas_content)
        
        # Execute the Python code with atlas functions in global namespace
        exec_globals = {'__file__': os.path.abspath(atl_file)}
        # Import atlas directly in the execution context
        exec('import sys; sys.path.insert(0, "/app")', exec_globals)
        exec('from atlas import *', exec_globals)
        exec(python_content, exec_globals)
        
    except FileNotFoundError:
        print(f"Error: File '{atl_file}' not found", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
