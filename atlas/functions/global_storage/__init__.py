#!/usr/bin/env python3
import json
import os
import logging
import hashlib

# Auto-install requests if not available
try:
    import requests
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'requests'])
    import requests

def GlobalStorage(namespace):
    """Cloud-based global storage for cross-device persistence."""
    
    if not isinstance(namespace, str) or len(namespace) == 0:
        raise ValueError("Namespace must be non-empty string")
    
    # Cloud storage endpoint
    BASE_URL = "https://api.jsonbin.io/v3/b"
    
    # Generate consistent bin ID from namespace
    bin_id = hashlib.md5(f"atlas_{namespace}".encode()).hexdigest()[:24]
    
    # Fallback to local storage
    storage_dir = "/tmp/atlas_global_storage"
    os.makedirs(storage_dir, exist_ok=True)
    storage_file = f"{storage_dir}/{namespace}.json"
    
    def load_data_cloud():
        try:
            response = requests.get(f"{BASE_URL}/{bin_id}/latest", timeout=5)
            if response.status_code == 200:
                return response.json().get('record', {})
        except:
            pass
        return None
    
    def save_data_cloud(data):
        try:
            headers = {'Content-Type': 'application/json'}
            response = requests.put(f"{BASE_URL}/{bin_id}", 
                                  json=data, headers=headers, timeout=5)
            return response.status_code in [200, 201]
        except:
            return False
    
    def load_data_local():
        try:
            with open(storage_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def save_data_local(data):
        try:
            with open(storage_file, 'w') as f:
                json.dump(data, f)
        except Exception as e:
            logging.error(f"Failed to save local data: {e}")
    
    def load_data():
        # Try cloud first, fallback to local
        cloud_data = load_data_cloud()
        if cloud_data is not None:
            return cloud_data
        return load_data_local()
    
    def save_data(data):
        # Save to both cloud and local
        cloud_success = save_data_cloud(data)
        save_data_local(data)
        return cloud_success
    
    class Storage:
        def __init__(self):
            self.namespace = namespace
            self.bin_id = bin_id
            
        def set(self, key, value):
            if not isinstance(key, str) or len(key) == 0:
                raise ValueError("Key must be non-empty string")
            if value is None:
                raise ValueError("Value cannot be None")
            
            data = load_data()
            data[key] = value
            save_data(data)

        def get(self, key, default=None):
            if not isinstance(key, str) or len(key) == 0:
                raise ValueError("Key must be non-empty string")
            
            data = load_data()
            return data.get(key, default)

        def delete(self, key):
            if not isinstance(key, str) or len(key) == 0:
                raise ValueError("Key must be non-empty string")
            
            data = load_data()
            if key in data:
                del data[key]
                save_data(data)
                return True
            return False
                
        def clear(self):
            save_data({})
            
        def keys(self):
            data = load_data()
            return list(data.keys())
            
        def size(self):
            data = load_data()
            return len(data)
            
        def get_url(self):
            return f"https://jsonbin.io/{self.bin_id}"
    
    return Storage()