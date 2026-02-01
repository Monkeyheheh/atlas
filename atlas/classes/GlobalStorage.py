import json
import logging
import requests


class GlobalStorage:
    """Enhanced global storage class with improved error handling and security."""
    
    def __init__(self, namespace: str):
        """Initialize storage with namespace validation."""
        if not isinstance(namespace, str) or len(namespace) == 0:
            raise ValueError("Namespace must be non-empty string")
        self.namespace = namespace
        self.data = {}
        self.paste_url = None  # Store the paste URL/ID
        self._timeout = 30  # Network timeout in seconds

    def _save_to_paste(self):
        """Save data to paste.rs with error handling and validation."""
        try:
            payload = json.dumps(self.data, separators=(',', ':'))  # Compact JSON
            response = requests.post(
                "https://paste.rs", 
                data=payload.encode('utf-8'),
                headers={'Content-Type': 'text/plain'},
                timeout=self._timeout
            )
            response.raise_for_status()
            self.paste_url = response.text.strip()
            logging.debug(f"Data saved to paste: {self.paste_url}")
        except requests.RequestException as e:
            raise RuntimeError(f"Failed to save data to paste.rs: {e}") from e
        except Exception as e:
            raise RuntimeError(f"Unexpected error saving data: {e}") from e

    def _load_from_paste(self):
        """Load data from paste.rs with validation and error handling."""
        if not self.paste_url:
            self.data = {}
            return
            
        try:
            # Validate URL format
            if not self.paste_url.startswith('https://paste.rs/'):
                raise ValueError("Invalid paste.rs URL format")
                
            response = requests.get(self.paste_url, timeout=self._timeout)
            response.raise_for_status()
            
            # Parse JSON with validation
            self.data = json.loads(response.text)
            if not isinstance(self.data, dict):
                raise ValueError("Invalid data format: expected dictionary")
                
            logging.debug(f"Data loaded from paste: {self.paste_url}")
        except requests.RequestException as e:
            logging.warning(f"Failed to load data from paste.rs: {e}")
            self.data = {}  # Fallback to empty data
        except (json.JSONDecodeError, ValueError) as e:
            logging.warning(f"Invalid data format in paste: {e}")
            self.data = {}  # Fallback to empty data
        except Exception as e:
            logging.warning(f"Unexpected error loading data: {e}")
            self.data = {}  # Fallback to empty data

    def set(self, key, value):
        """Set a key-value pair with validation and automatic save."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
        if value is None:
            raise ValueError("Value cannot be None")
            
        self.data[key] = value
        self._save_to_paste()
        logging.debug(f"Set key '{key}' in namespace '{self.namespace}'")

    def get(self, key, default=None):
        """Get a value by key with automatic load and validation."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
            
        self._load_from_paste()
        value = self.data.get(key, default)
        logging.debug(f"Get key '{key}' from namespace '{self.namespace}': {'found' if key in self.data else 'not found'}")
        return value

    def delete(self, key):
        """Delete a key with validation and automatic save."""
        if not isinstance(key, str) or len(key) == 0:
            raise ValueError("Key must be non-empty string")
            
        self._load_from_paste()
        if key in self.data:
            del self.data[key]
            self._save_to_paste()
            logging.debug(f"Deleted key '{key}' from namespace '{self.namespace}'")
            return True
        else:
            logging.debug(f"Key '{key}' not found in namespace '{self.namespace}'")
            return False
            
    def clear(self):
        """Clear all data in the namespace."""
        self.data = {}
        self._save_to_paste()
        logging.debug(f"Cleared all data in namespace '{self.namespace}'")
        
    def keys(self):
        """Get all keys in the namespace."""
        self._load_from_paste()
        return list(self.data.keys())
        
    def size(self):
        """Get the number of items in the namespace."""
        self._load_from_paste()
        return len(self.data)