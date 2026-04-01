"""Tests for configuration management."""

import os
from pathlib import Path
from tempfile import NamedTemporaryFile

import pytest

from src.core.config import Config, load_config
from src.core.exceptions import ConfigError


class TestConfig:
    """Tests for Config class."""

    def test_load_default_config(self) -> None:
        """Test loading default configuration."""
        config = Config()
        assert "app" in config
        assert config.app["name"] == "Home AI Agent"

    def test_load_custom_config(self) -> None:
        """Test loading custom configuration file."""
        with NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            f.write("app:\n  name: Custom Agent\n")
            temp_path = Path(f.name)

        try:
            config = Config(temp_path)
            assert config.app["name"] == "Custom Agent"
        finally:
            temp_path.unlink()

    def test_nested_access(self) -> None:
        """Test nested configuration access."""
        config = Config()
        assert config.get("database.type") == "sqlite"
        assert config.get("database.nonexistent", "default") == "default"

    def test_env_override_log_level(self) -> None:
        """Test environment variable override for log level."""
        original = os.environ.get("HOME_AI_LOG_LEVEL")
        try:
            os.environ["HOME_AI_LOG_LEVEL"] = "DEBUG"
            config = Config()
            assert config.logging["console_level"] == "DEBUG"
        finally:
            if original:
                os.environ["HOME_AI_LOG_LEVEL"] = original
            else:
                os.environ.pop("HOME_AI_LOG_LEVEL", None)

    def test_env_override_db_path(self) -> None:
        """Test environment variable override for database path."""
        original = os.environ.get("HOME_AI_DB_PATH")
        try:
            os.environ["HOME_AI_DB_PATH"] = "/custom/path.db"
            config = Config()
            assert config.database["path"] == "/custom/path.db"
        finally:
            if original:
                os.environ["HOME_AI_DB_PATH"] = original
            else:
                os.environ.pop("HOME_AI_DB_PATH", None)

    def test_missing_config_file(self) -> None:
        """Test error on missing configuration file."""
        with pytest.raises(ConfigError, match="not found"):
            Config(Path("/nonexistent/config.yaml"))

    def test_attribute_access(self) -> None:
        """Test attribute-style access to config."""
        config = Config()
        assert config.app["version"] == "0.1.0"

    def test_missing_attribute(self) -> None:
        """Test error on missing attribute."""
        config = Config()
        with pytest.raises(AttributeError, match="nonexistent"):
            _ = config.nonexistent

    def test_contains(self) -> None:
        """Test 'in' operator for config."""
        config = Config()
        assert "app" in config
        assert "nonexistent" not in config


class TestLoadConfig:
    """Tests for load_config function."""

    def test_load_with_path(self) -> None:
        """Test loading config with explicit path."""
        with NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            f.write("app:\n  name: Test\n")
            temp_path = Path(f.name)

        try:
            config = load_config(temp_path)
            assert config.app["name"] == "Test"
        finally:
            temp_path.unlink()

    def test_load_with_env(self) -> None:
        """Test loading config from environment variable."""
        with NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            f.write("app:\n  name: Env Config\n")
            temp_path = Path(f.name)

        original = os.environ.get("HOME_AI_CONFIG")
        try:
            os.environ["HOME_AI_CONFIG"] = str(temp_path)
            config = load_config()
            assert config.app["name"] == "Env Config"
        finally:
            if original:
                os.environ["HOME_AI_CONFIG"] = original
            else:
                os.environ.pop("HOME_AI_CONFIG", None)
            temp_path.unlink()
