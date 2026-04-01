"""
Exception hierarchy for Home AI Agent.

All custom exceptions inherit from HomeAIError for consistent error handling.
"""


class HomeAIError(Exception):
    """Base exception for Home AI Agent."""

    def __init__(self, message: str, details: dict | None = None) -> None:
        """Initialize exception with message and optional details.

        Args:
            message: Human-readable error message.
            details: Additional context about the error.
        """
        super().__init__(message)
        self.message = message
        self.details = details or {}

    def __str__(self) -> str:
        if self.details:
            return f"{self.message} - {self.details}"
        return self.message


class ConfigError(HomeAIError):
    """Configuration-related errors."""

    pass


class ModuleLoadError(HomeAIError):
    """Module loading and initialization errors."""

    pass


class DatabaseError(HomeAIError):
    """Database connection and operation errors."""

    pass


class VoiceError(HomeAIError):
    """Voice processing errors."""

    pass


class MemoryError(HomeAIError):
    """Memory storage and retrieval errors."""

    pass


class IoTError(HomeAIError):
    """IoT device communication errors."""

    pass


class VisionError(HomeAIError):
    """Visual recognition errors."""

    pass
