# Atlas Programming Language

Atlas is a Python-superset language that adds preprocessing features while maintaining full Python compatibility.

## Installation

Run the setup script to install dependencies:
```bash
./setup.sh
```

## Language Features

### Comments
Use `--` for Atlas comments (converted to Python `#`):
```atlas
-- This is an Atlas comment
print("Hello World")  # This is a Python comment
```

### Module Installation
Use `install` keyword to automatically install Python packages:
```atlas
install requests
install numpy

import requests
import numpy as np
```

### Runtime Functions
Atlas provides 40+ built-in functions for common operations:

#### File Operations
```atlas
writefile("data.txt", "Hello World")
content = readfile("data.txt")
writeapp("data.txt", "Appended text")
copy_file("source.txt", "dest.txt")
move_file("old.txt", "new.txt")
delete_file("temp.txt")
backup_file("important.txt")
size = get_size("file.txt")
files = list_files(".")
if file_exists("config.txt"):
    show("Config found")
```

#### Data Processing
```atlas
# JSON operations
data = {"key": "value"}
json_save(data, "data.json")
loaded = json_load("data.json")

# CSV operations
csv_data = [{"name": "John", "age": 30}]
csv_write(csv_data, "people.csv")
people = csv_read("people.csv")

# Compression
compressed = compress_text("Large text data")
original = decompress_text(compressed)
```

#### Encryption/Decryption
```atlas
key = genpass(16)
encrypted = encrypt("secret message", key)
decrypted = decrypt(encrypted, key)
```

#### Network Operations
```atlas
response = http_get("https://api.example.com")
post_result = http_post("https://api.example.com", {"data": "value"})
download_file("https://example.com/file.zip", "local.zip")
my_ip = get_ip()
if ping_host("google.com"):
    show("Internet connected")
```

#### System Information
```atlas
info = system_info()
show(f"OS: {info['system']}")
disk = disk_usage(".")
mem = memory_usage()
show(f"Free disk: {disk['free']} bytes")
```

#### Time and Date
```atlas
now = timestamp()
formatted = format_date(now, "%Y-%m-%d")
days = days_between("2024-01-01", "2024-12-31")
sleep(2)  # Wait 2 seconds
```

#### Random and Crypto
```atlas
rand_num = random_int(1, 100)
choice = random_choice(["a", "b", "c"])
hash_val = hash_text("data", "sha256")
unique_id = uuid_gen()
```

#### Validation
```atlas
if is_email("user@domain.com"):
    show("Valid email")
if is_url("https://example.com"):
    show("Valid URL")
if validate_json('{"key": "value"}'):
    show("Valid JSON")
```

#### Environment and Logging
```atlas
set_env("MY_VAR", "value")
value = get_env("MY_VAR")
log_message("Application started", "INFO")
```

#### Archive Operations
```atlas
zip_files(["file1.txt", "file2.txt"], "archive.zip")
unzip_files("archive.zip", "./extracted/")
```

#### Encoding
```atlas
encoded = encode_base64("text")
decoded = decode_base64(encoded)
hex_data = encode_hex("text")
binary_data = encode_binary("text")
```

#### System Operations
```atlas
run("ls -la")  # Returns output
runos("mkdir test")  # Executes command
show("Display text")  # Print function
```

#### Storage
```atlas
storage = GlobalStorage("my-app")
storage.set("key", "value")
data = storage.get("key")
```

## Usage

### Running Atlas Files
```bash
python atlas/atlas.py script.atl
```

### Example Atlas Program
```atlas
-- example.atl
install requests

-- Generate secure password
password = genpass(20)
show(f"Generated password: {password}")

-- File operations
writefile("config.txt", "app_name=MyApp")
config = readfile("config.txt")
show(f"Config: {config}")

-- Encryption
secret = "confidential data"
encrypted = encrypt(secret, password)
show(f"Encrypted: {encrypted}")

-- Storage
storage = GlobalStorage("example")
storage.set("encrypted_data", encrypted)
```

## Module Structure

Atlas uses a modular architecture:
- `atlas/functions/` - Individual function modules
- `atlas/classes/` - Class definitions
- `atlas/exceptions/` - Custom exceptions
- `atlas/constants/` - Configuration constants

## Python Compatibility

All valid Python code runs unchanged in Atlas:
```atlas
-- Pure Python works perfectly
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

result = fibonacci(10)
show(f"Fibonacci(10) = {result}")
```