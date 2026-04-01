"""
Configuration management for Home AI Agent.

Supports:
- YAML configuration files
- Environment variable overrides
- Nested attribute access
- Configuration validation
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml

from src.core.exceptions import ConfigError


class Config:
    """Configuration manager with nested access and validation."""

    def __init__(self, config_path: Path | None = None) -> None:
        """Initialize configuration from file or defaults.

        Args:
            config_path: Path to YAML config file. If None, uses default.

        Raises:
            ConfigError: If config file cannot be loaded.
        """
        self._config: dict[str, Any] = {}

        # Load default config
        default_path = Path(__file__).parent.parent.parent / "config" / "default_config.yaml"
        self._load_file(default_path)

        # Override with custom config if provided
        if config_path:
            self._load_file(config_path)

        # Apply environment variable overrides
        self._apply_env_overrides()

    def _load_file(self, path: Path) -> None:
        """Load configuration from YAML file.

        Args:
            path: Path to YAML file.

        Raises:
            ConfigError: If file cannot be read or parsed.
        """
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                if data:
                    self._merge(data)
        except FileNotFoundError:
            raise ConfigError(f"Configuration file not found: {path}")
        except yaml.YAMLError as e:
            raise ConfigError(f"Invalid YAML in {path}: {e}")

    def _merge(self, data: dict[str, Any]) -> None:
        """Deep merge new data into existing config.

        Args:
            data: Configuration dict to merge.
        """

        def _deep_merge(base: dict, updates: dict) -> dict:
            for key, value in updates.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    base[key] = _deep_merge(base[key], value)
                else:
                    base[key] = value
            return base

        self._config = _deep_merge(self._config.copy(), data)

    def _apply_env_overrides(self) -> None:
        """Apply environment variable overrides.

        Environment variables:
        - HOME_AI_CONFIG: Path to custom config file
        - HOME_AI_LOG_LEVEL: Override log level
        - HOME_AI_DB_PATH: Override database path
        """
        # Override log level from env
        if log_level := os.environ.get("HOME_AI_LOG_LEVEL"):
            if "logging" not in self._config:
                self._config["logging"] = {}
            self._config["logging"]["console_level"] = log_level

        # Override database path from env
        if db_path := os.environ.get("HOME_AI_DB_PATH"):
            if "database" not in self._config:
                self._config["database"] = {}
            self._config["database"]["path"] = db_path

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value with dotted key access.

        Args:
            key: Dotted key path (e.g., "database.path").
            default: Default value if key not found.

        Returns:
            Configuration value or default.
        """
        keys = key.split(".")
        value = self._config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def __getattr__(self, name: str) -> Any:
        """Allow attribute access to top-level config keys.

        Returns:
            Configuration value for the key.

        Raises:
            AttributeError: If key doesn't exist.
        """
        if name.startswith("_"):
            raise AttributeError(f"'{type(self).__name__}' has no attribute '{name}'")

        if name in self._config:
            return self._config[name]

        raise AttributeError(f"Configuration has no key '{name}'")

    def __contains__(self, key: str) -> bool:
        """Check if configuration key exists.

        Args:
            key: Configuration key.

        Returns:
            True if key exists.
        """
        return key in self._config

    def to_dict(self) -> dict[str, Any]:
        """Return configuration as dictionary.

        Returns:
            Copy of configuration dictionary.
        """
        return self._config.copy()


def load_config(config_path: Path | str | None = None) -> Config:
    """Load configuration from file or environment.

    Args:
        config_path: Optional path to config file.If None, uses HOME_AI_CONFIG
            env var or default config.

    Returns:
        Loaded configuration.

    Raises:
        ConfigError: If configuration cannot be loaded.
    """
    if config_path is None:
        config_path = os.environ.get("HOME_AI_CONFIG")

    if config_path:
        path = Path(config_path)
        if not path.exists():
            raise ConfigError(f"Configuration file not found: {path}")
        return Config(path)

    return Config()
