import json
import logging
import os

# Auto-install requests if not available
try:
    import requests
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'requests'])
    import requests


class GlobalStorage:
    """
    Global storage with cloud backup via dpaste.com.
    
    Usage:
    - Same device/namespace: Data syncs automatically
    - Different devices: Use from_url() with the URL from get_url()
    """
    
    def __init__(self, namespace: str):
        """Initialize storage with namespace validation."""
        if not isinstance(namespace, str) or len(namespace) == 0:
            raise ValueError("Namespace must be non-empty string")
        
        self.namespace = namespace
        self._timeout = 10
        
        # Local storage
        self.storage_dir = "/tmp/atlas_global_storage"
        os.makedirs(self.storage_dir, exist_ok=True)
        self.storage_file = f"{self.storage_dir}/{namespace}.json"
        self.url_file = f"{self.storage_dir}/{namespace}_url.txt"
        
        self.data = {}
        self.paste_url = self._load_url()
    
    @classmethod
    def from_url(cls, url: str, namespace: str = None):
        """
        Create a GlobalStorage instance from a dpaste URL.
        Use this on a different device to access shared data.
        
        Example:
            storage = GlobalStorage.from_url('https://dpaste.com/ABC123')
        """
        if namespace is None:
            namespace = url.split('/')[-1]
        instance = cls(namespace)
        instance.paste_url = url
        instance._save_url(url)
        instance._load_data()
        return instance

    def _load_url(self):
        """Load the paste URL from local storage."""
        try:
            with open(self.url_file, 'r') as f:
                return f.read().strip()
        except FileNotFoundError:
            return None
    
    def _save_url(self, url):
        """Save the paste URL to local storage."""
        try:
            with open(self.url_file, 'w') as f:
                f.write(url)
            self.paste_url = url
        except Exception as e:
            logging.error(f"Failed to save URL: {e}")

    def _load_from_cloud(self):
        """Load data from cloud storage."""
        if not self.paste_url:
            return None
        try:
            response = requests.get(f"{self.paste_url}.txt", timeout=self._timeout)
            if response.status_code == 200:
                return json.loads(response.text)
        except:
            pass
        return None
    
    def _save_to_cloud(self):
        """Save data to cloud storage."""
        try:
            response = requests.post(
                "https://dpaste.com/api/v2/",
                data={
                    'content': json.dumps(self.data),
                    'syntax': 'json',
                    'expiry_days': 365
                },
                timeout=self._timeout
            )
            if response.status_code == 201:
                url = response.text.strip()
                self._save_url(url)
                return True
        except:
            pass
        return False
    
    def _load_from_local(self):
        """Load data from local storage."""
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_to_local(self, data):
        """Save data to local storage."""
        try:
            with open(self.storage_file, 'w') as f:
                json.dump(data, f)
        except Exception as e:
            logging.error(f"Failed to save local data: {e}")
    
    def _load_data(self):
        """Load data from storage (cloud first, then local)."""
        cloud_data = self._load_from_cloud()
        if cloud_data is not None:
            self.data = cloud_data
            self._save_to_local(cloud_data)
        else:
            self.data = self._load_from_local()
    
    def _save_data(self):
        """Save data to storage (both cloud and local)."""
        self._save_to_cloud()
        self._save_to_local(self.data)

    def set(self, key, value):
        """Set a key-value pair with validation and automatic save."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
        if value is None:
            raise ValueError("Value cannot be None")
        
        self._load_data()
        self.data[key] = value
        self._save_data()
        logging.debug(f"Set key '{key}' in namespace '{self.namespace}'")

    def get(self, key, default=None):
        """Get a value by key with automatic load and validation."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
        
        self._load_data()
        value = self.data.get(key, default)
        logging.debug(f"Get key '{key}' from namespace '{self.namespace}': {'found' if key in self.data else 'not found'}")
        return value

    def delete(self, key):
        """Delete a key with validation and automatic save."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
        
        self._load_data()
        if key in self.data:
            del self.data[key]
            self._save_data()
            logging.debug(f"Deleted key '{key}' from namespace '{self.namespace}'")
            return True
        else:
            logging.debug(f"Key '{key}' not found in namespace '{self.namespace}'")
            return False
            
    def clear(self):
        """Clear all data in the namespace."""
        self.data = {}
        self._save_data()
        logging.debug(f"Cleared all data in namespace '{self.namespace}'")
        
    def keys(self):
        """Get all keys in the namespace."""
        self._load_data()
        return list(self.data.keys())
        
    def size(self):
        """Get the number of items in the namespace."""
        self._load_data()
        return len(self.data)
        
    def get_url(self):
        """
        Get the cloud storage URL for this namespace.
        Share this URL to access data from other devices using from_url().
        """
        if not self.paste_url:
            return "No cloud URL yet - data will be uploaded on first set()"
        return self.paste_url
