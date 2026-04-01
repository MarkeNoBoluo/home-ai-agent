"""
Structured logging configuration for Home AI Agent.

Features:
- JSON structured logging for file output (machine-parseable)
- Human-readable console output for development
- Separate error log file
- Log rotation to prevent disk exhaustion
- Standardized log fields for all modules
"""

from __future__ import annotations

import logging
import sys
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import TYPE_CHECKING

try:
    from pythonjsonlogger import jsonlogger

    _JSON_LOGGER_AVAILABLE = True
except ImportError:
    jsonlogger = None  # type: ignore
    _JSON_LOGGER_AVAILABLE = False

if TYPE_CHECKING:
    from src.core.config import Config


if _JSON_LOGGER_AVAILABLE:

    class CustomJsonFormatter(jsonlogger.JsonFormatter):
        """Custom JSON formatter with structured fields.

        Adds standardized fields to all log records:
        - timestamp: ISO 8601 format
        - level: Log level name
        - module: Logger name
        - function: Function name
        - line: Line number
        """

        def add_fields(
            self,
            log_record: dict,
            record: logging.LogRecord,
            message_dict: dict,
        ) -> None:
            """Add custom fields to log record.

            Args:
                log_record: The log record dict to modify.
                record: The original logging record.
                message_dict: Message dict from formatter.
            """
            super().add_fields(log_record, record, message_dict)

            # Add standardized timestamp
            log_record["timestamp"] = datetime.now(timezone.utc).isoformat()

            # Add log level
            log_record["level"] = record.levelname

            # Add location info
            log_record["module"] = record.module
            log_record["function"] = record.funcName
            log_record["line"] = record.lineno

            # Add logger name (short)
            log_record["logger"] = record.name

            # Rename 'message' if using json logger style
            if "message" not in log_record and "msg" in record.__dict__:
                log_record["message"] = record.getMessage()

            # Remove excess fields that aren't needed
            for field in ["name", "msg", "args", "created", "msecs", "relativeCreated"]:
                log_record.pop(field, None)
else:
    # Fallback formatter when pythonjsonlogger is not available
    CustomJsonFormatter = None  # type: ignore
    """Custom JSON formatter with structured fields.

    Adds standardized fields to all log records:
    - timestamp: ISO 8601 format
    - level: Log level name
    - module: Logger name
    - function: Function name
    - line: Line number
    """

    def add_fields(
        self,
        log_record: dict,
        record: logging.LogRecord,
        message_dict: dict,
    ) -> None:
        """Add custom fields to log record.

        Args:
            log_record: The log record dict to modify.
            record: The original logging record.
            message_dict: Message dict from formatter.
        """
        super().add_fields(log_record, record, message_dict)

        # Add standardized timestamp
        log_record["timestamp"] = datetime.now(timezone.utc).isoformat()

        # Add log level
        log_record["level"] = record.levelname

        # Add location info
        log_record["module"] = record.module
        log_record["function"] = record.funcName
        log_record["line"] = record.lineno

        # Add logger name (short)
        log_record["logger"] = record.name

        # Rename 'message' if using json logger style
        if "message" not in log_record and "msg" in record.__dict__:
            log_record["message"] = record.getMessage()

        # Remove excess fields that aren't needed
        for field in ["name", "msg", "args", "created", "msecs", "relativeCreated"]:
            log_record.pop(field, None)


class ColoredConsoleFormatter(logging.Formatter):
    """Colored console formatter for human-readable output.

    Adds ANSI color codes to log levels for better readability
    in terminal.
    """

    # ANSI color codes
    COLORS = {
        "DEBUG": "\033[36m",  # Cyan
        "INFO": "\033[32m",  # Green
        "WARNING": "\033[33m",  # Yellow
        "ERROR": "\033[31m",  # Red
        "CRITICAL": "\033[35m",  # Magenta
    }
    RESET = "\033[0m"

    def format(self, record: logging.LogRecord) -> str:
        """Format log record with color.

        Args:
            record: The log record to format.

        Returns:
            Formatted log string.
        """
        color = self.COLORS.get(record.levelname, self.RESET)
        record.levelname = f"{color}{record.levelname}{self.RESET}"
        return super().format(record)


def setup_logging(
    log_dir: Path,
    console_level: str = "INFO",
    file_level: str = "DEBUG",
    json_logs: bool = True,
    max_bytes: int = 10_000_000,  # 10MB
    backup_count: int = 5,
) -> None:
    """Configure logging for the application.

    Sets up three handlers:
    1. Console: Human-readable, INFO level
    2. File: JSON structured, DEBUG level, rotated
    3. Error: Human-readable, ERROR level, rotated

    Args:
        log_dir: Directory for log files.
        console_level: Minimum level for console output.
        file_level: Minimum level for file output.
        json_logs: Use JSON format for file logs.
        max_bytes: Maximum size before rotation.
        backup_count: Number of backup files to keep.
    """
    log_dir = Path(log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    # Root logger - set level to lowest to allow all handlers to filter
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)  # Let handlers filter

    # Clear existing handlers to avoid duplicates
    root_logger.handlers.clear()

    # Console handler (human-readable)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, console_level.upper(), logging.INFO))
    console_formatter = ColoredConsoleFormatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S",
    )
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)

    # File handler (JSON structured with rotation)
    file_handler = RotatingFileHandler(
        log_dir / "app.log",
        maxBytes=max_bytes,
        backupCount=backup_count,
    )
    file_handler.setLevel(getattr(logging, file_level.upper(), logging.DEBUG))

    if json_logs and CustomJsonFormatter is not None:
        file_formatter = CustomJsonFormatter("%(timestamp)s %(level)s %(name)s %(message)s")
    else:
        file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(file_formatter)
    root_logger.addHandler(file_handler)

    # Error handler (ERROR and above only)
    error_handler = RotatingFileHandler(
        log_dir / "errors.log",
        maxBytes=max_bytes,
        backupCount=backup_count,
    )
    error_handler.setLevel(logging.ERROR)
    error_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(pathname)s:%(lineno)d - %(message)s"
    )
    error_handler.setFormatter(error_formatter)
    root_logger.addHandler(error_handler)

    # Log initial message
    root_logger.info(
        "Logging configured",
        extra={
            "log_dir": str(log_dir),
            "console_level": console_level,
            "file_level": file_level,
            "json_logs": json_logs,
        },
    )


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance with the given name.

    Args:
        name: Logger name (typically __name__).

    Returns:
        Logger instance.
    """
    return logging.getLogger(name)
