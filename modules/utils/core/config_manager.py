"""
Narativa-Xploit v2.0 - ConfigManager
Author: @Seven7DeadlySin

Centralized configuration management untuk utils framework
"""

import os
import yaml
from typing import Any, Optional


class ConfigManager:
    """
    Centralized configuration management

    Provides:
    - YAML-based configuration
    - Default values
    - Nested key access
    - Configuration validation
    """

    DEFAULT_CONFIG = {
        'timeouts': {
            'connect': 10,
            'read': 30
        },
        'rate_limits': {
            'default': 10,  # requests per second
            'per_source': {}
        },
        'retries': {
            'max_attempts': 3,
            'backoff_factor': 0.3
        },
        'user_agents': [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        ],
        'proxies': {
            'enabled': False,
            'list': []
        },
        'logging': {
            'level': 'INFO',
            'file': 'logs/utils.log',
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        },
        'security': {
            'encrypt_credentials': True,
            'key_file': 'config/.encryption_key'
        },
        'output': {
            'results_dir': 'output/results',
            'logs_dir': 'output/logs',
            'format': 'json'
        }
    }

    def __init__(self, config_file: str = 'config/utils.yaml'):
        """
        Initialize ConfigManager

        Args:
            config_file: Path to configuration file
        """
        self.config_file = config_file
        self.config = self._load_config()

    def _load_config(self) -> dict:
        """
        Load configuration from file or return defaults

        Returns:
            Configuration dictionary
        """
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    loaded_config = yaml.safe_load(f)

                # Merge with defaults (loaded config overrides defaults)
                return self._merge_configs(self.DEFAULT_CONFIG.copy(), loaded_config or {})

            except Exception as e:
                print(f"[!] Warning: Failed to load config from {self.config_file}: {e}")
                print(f"[!] Using default configuration")
                return self.DEFAULT_CONFIG.copy()
        else:
            # Create default config file
            self._save_default_config()
            return self.DEFAULT_CONFIG.copy()

    def _merge_configs(self, base: dict, override: dict) -> dict:
        """
        Recursively merge two config dictionaries

        Args:
            base: Base configuration
            override: Override configuration

        Returns:
            Merged configuration
        """
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                base[key] = self._merge_configs(base[key], value)
            else:
                base[key] = value
        return base

    def _save_default_config(self):
        """Save default configuration to file"""
        try:
            # Create directory if not exists
            os.makedirs(os.path.dirname(self.config_file) or '.', exist_ok=True)

            with open(self.config_file, 'w') as f:
                yaml.dump(self.DEFAULT_CONFIG, f, default_flow_style=False, indent=2)

            print(f"[+] Default configuration created: {self.config_file}")

        except Exception as e:
            print(f"[!] Warning: Failed to save default config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation

        Args:
            key: Configuration key (e.g., 'timeouts.read')
            default: Default value if key not found

        Returns:
            Configuration value or default

        Example:
            >>> config.get('timeouts.read', 30)
            30
        """
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value if value is not None else default

    def set(self, key: str, value: Any):
        """
        Set configuration value using dot notation

        Args:
            key: Configuration key (e.g., 'timeouts.read')
            value: Value to set

        Example:
            >>> config.set('timeouts.read', 60)
        """
        keys = key.split('.')
        config = self.config

        # Navigate to the parent of the target key
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        # Set the value
        config[keys[-1]] = value

    def save(self, filepath: Optional[str] = None):
        """
        Save configuration to file

        Args:
            filepath: Path to save configuration (defaults to original file)
        """
        filepath = filepath or self.config_file

        try:
            os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)

            with open(filepath, 'w') as f:
                yaml.dump(self.config, f, default_flow_style=False, indent=2)

            print(f"[+] Configuration saved: {filepath}")

        except Exception as e:
            print(f"[!] Error: Failed to save configuration: {e}")

    def reload(self):
        """Reload configuration from file"""
        self.config = self._load_config()

    def reset_to_defaults(self):
        """Reset configuration to default values"""
        self.config = self.DEFAULT_CONFIG.copy()

    def validate(self) -> bool:
        """
        Validate configuration values

        Returns:
            bool: True if valid, False otherwise
        """
        try:
            # Validate timeouts
            if self.get('timeouts.connect', 0) <= 0:
                print("[!] Invalid timeout.connect value")
                return False

            if self.get('timeouts.read', 0) <= 0:
                print("[!] Invalid timeout.read value")
                return False

            # Validate rate limits
            if self.get('rate_limits.default', 0) <= 0:
                print("[!] Invalid rate_limits.default value")
                return False

            # Validate retries
            if self.get('retries.max_attempts', 0) < 0:
                print("[!] Invalid retries.max_attempts value")
                return False

            return True

        except Exception as e:
            print(f"[!] Configuration validation failed: {e}")
            return False

    def get_all(self) -> dict:
        """
        Get all configuration

        Returns:
            Complete configuration dictionary
        """
        return self.config.copy()

    def __repr__(self) -> str:
        """String representation"""
        return f"<ConfigManager file='{self.config_file}'>"
