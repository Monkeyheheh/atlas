try:
    import yaml
    def yaml_save(data, filepath):
        """Save data as YAML file."""
        with open(filepath, 'w') as f:
            yaml.dump(data, f, default_flow_style=False)
except ImportError:
    def yaml_save(data, filepath):
        return "Error: PyYAML not installed"