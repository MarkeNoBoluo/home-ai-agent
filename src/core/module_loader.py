"""
Module loader for hot-pluggable plugin architecture.

Uses Python entry points for plugin discovery, enabling:
- Clean separation between plugin interface and implementation
- Runtime discovery without importing all plugins
- Dependency isolation per plugin
- Easy testing with mock entry points
"""

from __future__ import annotations

import asyncio
import importlib.metadata as metadata
import logging
from typing import Protocol, runtime_checkable

from src.core.exceptions import ModuleLoadError

logger = logging.getLogger(__name__)


@runtime_checkable
class Module(Protocol):
    """Protocol defining the interface for all plugins.

    All modules must implement this protocol to be loadable
    by the ModuleLoader.
    """

    @property
    def name(self) -> str:
        """Unique module identifier.

        Returns:
            Module name used for discovery and logging.
        """
        ...

    @property
    def version(self) -> str:
        """Module version string.

        Returns:
            Semantic version string (e.g., "1.0.0").
        """
        ...

    async def initialize(self, config: dict) -> None:
        """Initialize module with configuration.

        Called once during startup. Must complete within timeout.

        Args:
            config: Module-specific configuration from config file.

        Raises:
            ModuleInitError: If initialization fails.
        """
        ...

    async def shutdown(self) -> None:
        """Gracefully shutdown module.

        Release resources, close connections, save state.
        Called once during graceful shutdown.
        """
        ...

    def get_health_status(self) -> dict:
        """Return module health status for monitoring.

        Returns:
            Dict with keys:
            - 'status': 'healthy' | 'degraded' | 'unhealthy'
            - 'message': Human-readable status description
            - 'metrics': Optional key-value metrics
        """
        ...


class ModuleLoader:
    """Discovers and loads plugins via entry points."""

    ENTRY_POINT_GROUP = "home_ai_agent.plugins"

    def __init__(self) -> None:
        """Initialize module loader."""
        self._modules: dict[str, Module] = {}
        self._load_errors: dict[str, str] = {}

    def discover_modules(self) -> list[str]:
        """Discover all available plugin entry points.

        Returns:
            List of discovered module names.
        """
        entry_points = metadata.entry_points()

        if hasattr(entry_points, "select"):
            # Python 3.10+
            eps = entry_points.select(group=self.ENTRY_POINT_GROUP)
        else:
            # Python 3.9
            eps = entry_points.get(self.ENTRY_POINT_GROUP, [])

        discovered = [ep.name for ep in eps]
        logger.debug(f"Discovered modules: {discovered}")
        return discovered

    async def load_module(self, name: str, config: dict, timeout: float = 30.0) -> Module:
        """Load and initialize a plugin by name.

        Args:
            name: Plugin entry point name.
            config: Plugin configuration.
            timeout: Initialization timeout in seconds.

        Returns:
            Initialized module instance.

        Raises:
            ModuleLoadError: If module not found or init fails.
            asyncio.TimeoutError: If init exceeds timeout.
        """
        if name in self._modules:
            logger.warning(f"Module {name} already loaded")
            return self._modules[name]

        # Find entry point
        entry_points = metadata.entry_points()

        if hasattr(entry_points, "select"):
            eps = list(entry_points.select(group=self.ENTRY_POINT_GROUP, name=name))
        else:
            eps = [ep for ep in entry_points.get(self.ENTRY_POINT_GROUP, []) if ep.name == name]

        if not eps:
            raise ModuleLoadError(
                f"Plugin '{name}' not found", {"available": self.discover_modules()}
            )

        try:
            # Load the module class
            module_class = eps[0].load()
            module = module_class()

            # Validate it implements Module protocol
            if not isinstance(module, Module):
                raise ModuleLoadError(f"Plugin '{name}' does not implement Module protocol")

            # Initialize with timeout
            logger.info(f"Initializing module: {name} v{module.version}")
            await asyncio.wait_for(module.initialize(config), timeout=timeout)

            self._modules[name] = module
            logger.info(f"Loaded module: {name} v{module.version}")
            return module

        except asyncio.TimeoutError:
            error_msg = f"Module {name} init timed out after {timeout}s"
            logger.error(error_msg)
            self._load_errors[name] = error_msg
            raise

        except Exception as e:
            error_msg = f"Failed to load module {name}: {e}"
            logger.error(error_msg, exc_info=True)
            self._load_errors[name] = str(e)
            raise ModuleLoadError(f"Module load failed: {name}", {"error": str(e)}) from e

    async def unload_module(self, name: str) -> None:
        """Unload a module gracefully.

        Args:
            name: Module name to unload.

        Raises:
            KeyError: If module not loaded.
        """
        if name not in self._modules:
            return

        module = self._modules[name]
        try:
            logger.info(f"Shutting down module: {name}")
            await module.shutdown()
            del self._modules[name]
            logger.info(f"Unloaded module: {name}")
        except Exception as e:
            logger.error(f"Error unloading {name}: {e}")
            raise

    async def load_all(self, config: dict) -> dict[str, Module]:
        """Load all discovered plugins.

        Args:
            config: Configuration with module configs under 'modules' key.

        Returns:
            Dict of successfully loaded modules.
        """
        enabled = config.get("modules", {}).get("enabled", [])
        disabled = config.get("modules", {}).get("disabled", [])

        # If no explicit enabled list, discover all
        to_load = enabled if enabled else self.discover_modules()

        # Remove disabled modules
        to_load = [m for m in to_load if m not in disabled]

        loaded: dict[str, Module] = {}

        for name in to_load:
            module_config = config.get(name, {})
            try:
                module = await self.load_module(name, module_config)
                loaded[name] = module
            except Exception as e:
                logger.warning(f"Skipping module {name}: {e}")
                continue

        return loaded

    async def shutdown_all(self) -> None:
        """Unload all modules gracefully."""
        for name in list(self._modules.keys()):
            try:
                await self.unload_module(name)
            except Exception:
                pass

    def get_module(self, name: str) -> Module | None:
        """Get loaded module by name.

        Args:
            name: Module name.

        Returns:
            Module instance or None if not loaded.
        """
        return self._modules.get(name)

    def get_loaded_modules(self) -> dict[str, Module]:
        """Get all loaded modules.

        Returns:
            Dict of module name to instance.
        """
        return self._modules.copy()

    def get_load_errors(self) -> dict[str, str]:
        """Get module load errors.

        Returns:
            Dict of module name to error message.
        """
        return self._load_errors.copy()
