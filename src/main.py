#!/usr/bin/env python3
"""
Main entry point for Home AI Agent.

Handles:
- Configuration loading
- Module lifecycle (initialize, run, shutdown)
- Signal handling for graceful shutdown
- systemd notification
- Structured logging
- Prometheus metrics
- Health monitoring
"""

from __future__ import annotations

import asyncio
import logging
import os
import signal
import sys
import time
from pathlib import Path
from typing import Any

from src.core.config import Config, load_config
from src.core.exceptions import HomeAIError
from src.core.module_loader import ModuleLoader
from src.core.logging_system import setup_logging, get_logger
from src.core.metrics import (
    start_metrics_server,
    set_system_info,
    set_module_status,
    record_module_load,
    START_TIME,
)
from src.core.health import check_system_health, HealthStatus

# Configure logging early with defaults
logger = logging.getLogger(__name__)

# Global state
_shutdown_event: asyncio.Event | None = None
_loader: ModuleLoader | None = None
_start_time: float = 0.0


def setup_early_logging() -> None:
    """Setup logging before config is loaded.

    Uses environment variables or defaults.
    """
    log_level = os.environ.get("HOME_AI_LOG_LEVEL", "INFO")
    log_dir = Path(os.environ.get("HOME_AI_LOG_DIR", "logs"))

    setup_logging(
        log_dir=log_dir,
        console_level=log_level,
        file_level="DEBUG",
        json_logs=True,
    )


def setup_from_config(config: Config) -> None:
    """Reconfigure logging from loaded configuration.

    Args:
        config: Application configuration.
    """
    log_level = config.get("logging.console_level", "INFO")
    log_dir = Path(config.get("app.log_dir", "logs"))
    json_logs = config.get("logging.json_format", True)

    setup_logging(
        log_dir=log_dir,
        console_level=log_level,
        file_level=config.get("logging.file_level", "DEBUG"),
        json_logs=json_logs,
    )


def setup_metrics(config: Config) -> None:
    """Setup Prometheus metrics server.

    Args:
        config: Application configuration.
    """
    prometheus_port = config.get("logging.prometheus_port", 9090)

    try:
        start_metrics_server(prometheus_port)
    except Exception as e:
        logger.warning(f"Failed to start metrics server: {e}")


def sd_notify(message: str) -> None:
    """Send notification to systemd.

    Args:
        message: Notification message (e.g., "READY=1", "STATUS=Running").
    """
    socket_path = os.environ.get("NOTIFY_SOCKET")
    if not socket_path:
        return  # Not running under systemd

    import socket

    try:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
        sock.connect(socket_path)
        sock.sendall(message.encode())
        sock.close()
    except Exception:
        pass  # Ignore errors - systemd may not be listening


async def load_modules_with_metrics(loader: ModuleLoader, config: Config) -> dict[str, Any]:
    """Load modules with timing metrics.

    Args:
        loader: Module loader instance.
        config: Application configuration.

    Returns:
        Dict of loaded modules.
    """
    from src.core.metrics import record_module_load

    modules = await loader.load_all(config.to_dict())

    # Record load time for each module
    for name, module in modules.items():
        # Estimate based on startup time
        load_time = time.time() - _start_time
        record_module_load(name, load_time)
        set_module_status(name, 1)  # healthy

    return modules


async def run_application(config: Config) -> None:
    """Run the main application loop.

    Args:
        config: Application configuration.
    """
    global _loader, _shutdown_event, _start_time

    _loader = ModuleLoader()
    _shutdown_event = asyncio.Event()

    # Setup signal handlers
    loop = asyncio.get_running_loop()

    def signal_handler() -> None:
        """Handle shutdown signals."""
        logger.info("Shutdown signal received")
        if _shutdown_event:
            _shutdown_event.set()

    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, signal_handler)

    try:
        # Setup logging from config
        setup_from_config(config)

        # Set system info for metrics
        set_system_info(
            version=config.app["version"],
            python_version=sys.version.split()[0],
        )
        START_TIME.set_to_current_time()

        # Setup metrics server
        setup_metrics(config)

        logger.info(f"Starting {config.app['name']} v{config.app['version']}")

        # Load modules with metrics
        logger.info("Loading modules...")
        modules = await load_modules_with_metrics(_loader, config)

        if not modules:
            logger.warning("No modules loaded")
        else:
            logger.info(f"Loaded modules: {list(modules.keys())}")

        # Notify systemd that we're ready
        sd_notify("READY=1")
        sd_notify(f"STATUS=Running with {len(modules)} modules")

        # Run until shutdown
        logger.info("Application running, waiting for shutdown signal")
        await _shutdown_event.wait()

        # Shutdown
        logger.info("Shutting down...")

        # Update module statuses
        for name in modules.keys():
            set_module_status(name, -1)  # shutting down

        await _loader.shutdown_all()

        sd_notify("STATUS=Stopped")
        logger.info("Shutdown complete")

    except HomeAIError as e:
        logger.error(f"Application error: {e}", exc_info=True)
        sd_notify(f"STATUS=Error: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sd_notify(f"STATUS=Error: {e}")
        raise


async def async_main() -> None:
    """Async main entry point."""
    global _start_time
    _start_time = time.time()

    try:
        # Setup early logging (before config loads)
        setup_early_logging()

        # Load configuration
        config = load_config()

        # Run application
        await run_application(config)

    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


def main() -> None:
    """Main entry point."""
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
