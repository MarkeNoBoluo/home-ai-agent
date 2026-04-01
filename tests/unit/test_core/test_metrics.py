"""Tests for metrics module."""

import pytest

from src.core.metrics import (
    REQUEST_COUNT,
    REQUEST_LATENCY,
    ERROR_COUNT,
    MODULE_STATUS,
    set_system_info,
    record_module_load,
    set_module_status,
    record_request,
    record_error,
)


class TestMetrics:
    """Tests for metrics functions."""

    def test_set_system_info(self) -> None:
        """Test setting system info."""
        # Should not raise
        set_system_info("0.1.0", "3.11.0")

    def test_record_module_load(self) -> None:
        """Test recording module load time."""
        # Should not raise
        record_module_load("test_module", 0.5)

    def test_set_module_status(self) -> None:
        """Test setting module status."""
        # Should not raise
        set_module_status("test_module", 1)
        set_module_status("test_module", 0)
        set_module_status("test_module", -1)

    def test_record_request(self) -> None:
        """Test recording a request."""
        # Should not raise
        record_request("test_module", "test_endpoint", 0.1)

    def test_record_error(self) -> None:
        """Test recording an error."""
        # Should not raise
        record_error("test_module", "ConnectionError")

    def test_counter_increments(self) -> None:
        """Test that counters can be incremented."""
        initial = REQUEST_COUNT.labels(module="test", endpoint="test")._value.get()

        record_request("test", "test", 0.1)

        after = REQUEST_COUNT.labels(module="test", endpoint="test")._value.get()

        assert after == initial + 1

    def test_histogram_records(self) -> None:
        """Test that histogram records values."""
        # Should not raise
        REQUEST_LATENCY.labels(module="test", endpoint="test").observe(0.5)
