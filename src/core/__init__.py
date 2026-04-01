"""
Core framework module for Home AI Agent.

This module provides:
- Configuration management
- Module loading and lifecycle
- Database connection and ORM
- Logging and metrics
- Exception hierarchy
- Health monitoring
"""

from src.core.exceptions import (
    HomeAIError,
    ConfigError,
    ModuleLoadError,
    DatabaseError,
)
from src.core.config import Config, load_config
from src.core.module_loader import Module, ModuleLoader
from src.core.logging_system import setup_logging, get_logger
from src.core.metrics import (
    start_metrics_server,
    set_system_info,
    record_module_load,
    set_module_status,
    REQUEST_COUNT,
    REQUEST_LATENCY,
    ERROR_COUNT,
    MODULE_STATUS,
)
from src.core.health import (
    HealthStatus,
    HealthCheckResult,
    check_system_health,
    create_simple_health_response,
)

__all__ = [
    # Exceptions
    "HomeAIError",
    "ConfigError",
    "ModuleLoadError",
    "DatabaseError",
    # Config
    "Config",
    "load_config",
    # Module loader
    "Module",
    "ModuleLoader",
    # Logging
    "setup_logging",
    "get_logger",
    # Metrics
    "start_metrics_server",
    "set_system_info",
    "record_module_load",
    "set_module_status",
    "REQUEST_COUNT",
    "REQUEST_LATENCY",
    "ERROR_COUNT",
    "MODULE_STATUS",
    # Health
    "HealthStatus",
    "HealthCheckResult",
    "check_system_health",
    "create_simple_health_response",
]
