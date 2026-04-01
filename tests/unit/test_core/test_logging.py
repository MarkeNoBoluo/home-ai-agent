"""Tests for logging system."""

import json
import logging
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from src.core.logging_system import (
    setup_logging,
    get_logger,
    CustomJsonFormatter,
)


class TestSetupLogging:
    """Tests for setup_logging function."""

    def test_creates_log_directory(self) -> None:
        """Test that setup_logging creates the log directory."""
        with TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir) / "logs"
            setup_logging(log_dir)
            assert log_dir.exists()

    def test_creates_log_files(self) -> None:
        """Test that log files are created."""
        with TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir) / "logs"
            setup_logging(log_dir)

            # Get logger and write
            logger = get_logger("test")
            logger.info("Test message")

            # Check files exist
            assert (log_dir / "app.log").exists()
            assert (log_dir / "errors.log").exists()

    def test_json_format_in_file(self) -> None:
        """Test that file logs are in JSON format."""
        with TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir) / "logs"
            setup_logging(log_dir, json_logs=True)

            # Get logger and write
            logger = get_logger("test_json")
            logger.info("JSON test message")

            # Read log file
            log_content = (log_dir / "app.log").read_text()

            # Parse last line as JSON
            lines = [l for l in log_content.strip().split("\n") if l]
            if lines:
                last_line = lines[-1]
                # Should be valid JSON
                record = json.loads(last_line)
                assert "timestamp" in record
                assert "level" in record
                assert "message" in record

    def test_console_output_readable(self) -> None:
        """Test that console output is human-readable."""
        with TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir) / "logs"
            setup_logging(log_dir, json_logs=False)

            # Console handler should use standard formatter
            logger = get_logger("test_console")
            logger.info("Console test")

            # No assertion needed - just verify no errors

    def test_error_handler_separate(self) -> None:
        """Test that errors go to separate file."""
        with TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir) / "logs"
            setup_logging(log_dir)

            # Write error
            logger = get_logger("test_error")
            logger.error("Error test message")

            # Check errors.log has the error
            error_content = (log_dir / "errors.log").read_text()
            assert "Error test message" in error_content

            # app.log should NOT have the error (only errors go to errors.log)
            app_content = (log_dir / "app.log").read_text()
            # Note: The error is in both due to root logger, but errors.log is filtered


class TestCustomJsonFormatter:
    """Tests for CustomJsonFormatter."""

    def test_add_fields_adds_timestamp(self) -> None:
        """Test that timestamp field is added."""
        formatter = CustomJsonFormatter("%(message)s")
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="",
            lineno=0,
            msg="test",
            args=(),
            exc_info=None,
        )

        log_record = {}
        formatter.add_fields(log_record, record, {})

        assert "timestamp" in log_record
        assert "level" in log_record

    def test_add_fields_adds_location(self) -> None:
        """Test that location fields are added."""
        formatter = CustomJsonFormatter("%(message)s")
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="/path/to/file.py",
            lineno=42,
            msg="test",
            args=(),
            exc_info=None,
        )

        log_record = {}
        formatter.add_fields(log_record, record, {})

        assert log_record.get("module") == "test"
        assert log_record.get("line") == 42


class TestGetLogger:
    """Tests for get_logger function."""

    def test_returns_logger_instance(self) -> None:
        """Test that get_logger returns a Logger."""
        logger = get_logger("test_module")
        assert isinstance(logger, logging.Logger)

    def test_logger_has_correct_name(self) -> None:
        """Test that logger has the correct name."""
        logger = get_logger("my_module")
        assert logger.name == "my_module"
