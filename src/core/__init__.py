"""
Core framework module for Home AI Agent.

This module provides:
- Configuration management
- Module loading and lifecycle
- Database connection and ORM
- Logging and metrics
- Exception hierarchy
"""

from src.core.exceptions import (
    HomeAIError,
    ConfigError,
    ModuleLoadError,
    DatabaseError,
)

__all__ = [
    "HomeAIError",
    "ConfigError",
    "ModuleLoadError",
    "DatabaseError",
]
