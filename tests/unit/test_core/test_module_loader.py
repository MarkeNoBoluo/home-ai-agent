"""Tests for module loader."""

import asyncio
import pytest

from src.core.module_loader import Module, ModuleLoader
from src.core.exceptions import ModuleLoadError


class MockModule:
    """Mock module for testing."""

    def __init__(self, name: str = "mock", version: str = "1.0.0") -> None:
        self._name = name
        self._version = version
        self.initialized = False
        self.shut_down = False
        self._config_received = None

    @property
    def name(self) -> str:
        return self._name

    @property
    def version(self) -> str:
        return self._version

    async def initialize(self, config: dict) -> None:
        self._config_received = config
        self.initialized = True

    async def shutdown(self) -> None:
        self.shut_down = True

    def get_health_status(self) -> dict:
        return {
            "status": "healthy" if self.initialized else "unhealthy",
            "message": "Mock module running",
        }


class FailingModule:
    """Module that fails during initialization."""

    @property
    def name(self) -> str:
        return "failing"

    @property
    def version(self) -> str:
        return "1.0.0"

    async def initialize(self, config: dict) -> None:
        raise RuntimeError("Intentional initialization failure")

    async def shutdown(self) -> None:
        pass

    def get_health_status(self) -> dict:
        return {"status": "unhealthy", "message": "Failed to initialize"}


class SlowModule:
    """Module that initializes slowly."""

    @property
    def name(self) -> str:
        return "slow"

    @property
    def version(self) -> str:
        return "1.0.0"

    async def initialize(self, config: dict) -> None:
        await asyncio.sleep(10)  # Too slow

    async def shutdown(self) -> None:
        pass

    def get_health_status(self) -> dict:
        return {"status": "healthy", "message": "Slow module"}


class TestModuleLoader:
    """Tests for ModuleLoader class."""

    def test_discover_modules(self) -> None:
        """Test module discovery."""
        loader = ModuleLoader()
        # In test environment, no plugins registered
        discovered = loader.discover_modules()
        assert isinstance(discovered, list)

    def test_module_protocol_check(self) -> None:
        """Test that MockModule implements Module protocol."""
        module = MockModule()
        assert isinstance(module, Module)

    @pytest.mark.asyncio
    async def test_load_module_not_found(self) -> None:
        """Test loading non-existent module."""
        loader = ModuleLoader()
        with pytest.raises(ModuleLoadError, match="not found"):
            await loader.load_module("nonexistent", {})

    @pytest.mark.asyncio
    async def test_unload_not_loaded(self) -> None:
        """Test unloading module that was never loaded."""
        loader = ModuleLoader()
        # Should not raise
        await loader.unload_module("never_loaded")

    @pytest.mark.asyncio
    async def test_shutdown_all(self) -> None:
        """Test shutting down all modules."""
        loader = ModuleLoader()
        # Should not raise even with no modules
        await loader.shutdown_all()

    def test_get_module_not_loaded(self) -> None:
        """Test getting module that's not loaded."""
        loader = ModuleLoader()
        assert loader.get_module("nonexistent") is None

    def test_get_loaded_modules_empty(self) -> None:
        """Test getting loaded modules when none loaded."""
        loader = ModuleLoader()
        assert loader.get_loaded_modules() == {}

    def test_get_load_errors_empty(self) -> None:
        """Test getting load errors when none occurred."""
        loader = ModuleLoader()
        assert loader.get_load_errors() == {}
