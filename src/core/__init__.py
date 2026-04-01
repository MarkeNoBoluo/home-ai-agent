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
from src.core.database import Database, Base, get_db, init_db, close_db
from src.core.models import (
    SystemState,
    UserPreference,
    ConversationSession,
    VoiceCommand,
    MemoryEntry,
    PersonaConfig,
    IoTDevice,
    DeviceState,
    AutomationScene,
    SecurityEvent,
    CameraConfig,
)

__all__ = [
    # Exceptions
    "HomeAIError",
    "ConfigError",
    "ModuleLoadError",
    "DatabaseError",
    # Database
    "Database",
    "Base",
    "get_db",
    "init_db",
    "close_db",
    # Models
    "SystemState",
    "UserPreference",
    "ConversationSession",
    "VoiceCommand",
    "MemoryEntry",
    "PersonaConfig",
    "IoTDevice",
    "DeviceState",
    "AutomationScene",
    "SecurityEvent",
    "CameraConfig",
]
