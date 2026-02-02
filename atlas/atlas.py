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
        # Handle from imports
        elif 'from ' in stripped and ' import ' in stripped:
            processed_lines.append(line)
        # Handle regular imports  
        elif stripped.startswith('import '):
            processed_lines.append(line)
        # Handle install keyword
        elif stripped.startswith('install '):
            module_name = stripped[8:].strip()
            if module_name:
                # Special handling for known modules with different import names
                import_mapping = {
                    'argon2-cffi': 'argon2',
                    'Pillow': 'PIL',
                    'beautifulsoup4': 'bs4',
                    'python-dateutil': 'dateutil',
                    'msgpack-python': 'msgpack',
                    'PyYAML': 'yaml'
                }
                
                import_name = import_mapping.get(module_name, module_name.replace('-', '_'))
                
                # Generate Python import with auto-install fallback
                install_code = f"""
try:
    import {import_name}
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', '{module_name}'])
    import {import_name}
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
        exec_globals = {
            '__file__': os.path.abspath(atl_file),
            '__name__': '__main__',
            '__builtins__': __builtins__
        }
        # Import atlas directly in the execution context
        exec('import sys; sys.path.insert(0, "/app")', exec_globals)
        exec('from atlas import *', exec_globals)
        # Add common Python modules to globals for better compatibility
        exec('import os, sys, json, re, math, random, time, datetime', exec_globals)
        exec(python_content, exec_globals)
        
    except FileNotFoundError:
        print(f"Error: File '{atl_file}' not found", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
