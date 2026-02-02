try:
    import yaml
    def yaml_load(filepath):
        """Load YAML file."""
        with open(filepath, 'r') as f:
            return yaml.safe_load(f)
except ImportError:
    def yaml_load(filepath):
        return "Error: PyYAML not installed"