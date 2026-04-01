"""
Prometheus metrics export for Home AI Agent.

Provides standard metrics:
- System info and start time
- Request count and latency by module
- Error count by module and type
- Module status gauges
- Custom metrics per module

Metrics are exposed on a HTTP endpoint for Prometheus scraping.
"""

from __future__ import annotations

import logging
from typing import Any

try:
    from prometheus_client import (
        Counter,
        Histogram,
        Gauge,
        Info,
        start_http_server,
        REGISTRY,
    )

    _PROMETHEUS_AVAILABLE = True
except ImportError:
    Counter = None  # type: ignore
    Histogram = None  # type: ignore
    Gauge = None  # type: ignore
    Info = None  # type: ignore
    start_http_server = None  # type: ignore
    REGISTRY = None  # type: ignore
    _PROMETHEUS_AVAILABLE = False

logger = logging.getLogger(__name__)

# =============================================================================
# System Metrics
# =============================================================================

SYSTEM_INFO = (
    Info(
        "home_ai_system",
        "System information",
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

START_TIME = (
    Gauge(
        "home_ai_start_time_seconds",
        "Unix timestamp of application start",
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# Application Metrics
# =============================================================================

REQUEST_COUNT = (
    Counter(
        "home_ai_requests_total",
        "Total requests by module and endpoint",
        ["module", "endpoint"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

REQUEST_LATENCY = (
    Histogram(
        "home_ai_request_duration_seconds",
        "Request latency in seconds",
        ["module", "endpoint"],
        buckets=(0.005, 0.01, 0.025, 0.05, 0.075, 0.1, 0.25, 0.5, 0.75, 1.0, 2.5, 5.0, 7.5, 10.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

ERROR_COUNT = (
    Counter(
        "home_ai_errors_total",
        "Total errors by module and error type",
        ["module", "error_type"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# Module Metrics
# =============================================================================

MODULE_STATUS = (
    Gauge(
        "home_ai_module_status",
        "Module status (1=healthy, 0=degraded, -1=unhealthy/error)",
        ["module"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

MODULE_LOAD_TIME = (
    Histogram(
        "home_ai_module_load_time_seconds",
        "Time taken to load each module",
        ["module"],
        buckets=(0.1, 0.5, 1.0, 2.5, 5.0, 10.0, 30.0, 60.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# Database Metrics
# =============================================================================

DB_SESSIONS_ACTIVE = (
    Gauge(
        "home_ai_db_sessions_active",
        "Number of active database sessions",
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

DB_QUERY_DURATION = (
    Histogram(
        "home_ai_db_query_duration_seconds",
        "Database query duration",
        ["operation"],
        buckets=(0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# Voice Module Metrics (Phase 2)
# =============================================================================

VOICE_COMMANDS_TOTAL = (
    Counter(
        "home_ai_voice_commands_total",
        "Total voice commands processed",
        ["status"],  # success, failure, timeout
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

VOICE_STT_LATENCY = (
    Histogram(
        "home_ai_voice_stt_latency_seconds",
        "Speech-to-text latency",
        ["model"],
        buckets=(0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

VOICE_TTS_LATENCY = (
    Histogram(
        "home_ai_voice_tts_latency_seconds",
        "Text-to-speech latency",
        ["voice"],
        buckets=(0.1, 0.25, 0.5, 1.0, 2.5, 5.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# IoT Module Metrics (Phase 5)
# =============================================================================

IOT_DEVICES_TOTAL = (
    Gauge(
        "home_ai_iot_devices_total",
        "Total number of registered IoT devices",
        ["protocol"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

IOT_DEVICE_COMMANDS_TOTAL = (
    Counter(
        "home_ai_iot_device_commands_total",
        "Total IoT device commands",
        ["device_id", "command", "status"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

IOT_MQTT_MESSAGES = (
    Counter(
        "home_ai_iot_mqtt_messages_total",
        "Total MQTT messages",
        ["direction"],  # inbound, outbound
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

# =============================================================================
# Vision Module Metrics (Phase 6)
# =============================================================================

VISION_EVENTS_TOTAL = (
    Counter(
        "home_ai_vision_events_total",
        "Total security events detected",
        ["event_type", "camera_id"],
    )
    if _PROMETHEUS_AVAILABLE
    else None
)

VISION_DETECTION_LATENCY = (
    Histogram(
        "home_ai_vision_detection_latency_seconds",
        "Object detection latency",
        ["model"],
        buckets=(0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0),
    )
    if _PROMETHEUS_AVAILABLE
    else None
)


def start_metrics_server(port: int = 9090) -> None:
    """Start Prometheus metrics HTTP server.

    Starts a background thread that exposes metrics on the specified port.

    Args:
        port: Port number for the metrics endpoint (default 9090).

    Note:
        The metrics endpoint will be available at http://localhost:{port}/metrics
    """
    if not _PROMETHEUS_AVAILABLE:
        logger.warning("Prometheus client not available, metrics server not started")
        return

    try:
        # Check if already started
        collectors = list(REGISTRY._names_to_collectors.keys())
        if collectors:
            logger.warning("Metrics server may already be running")

        start_http_server(port)
        logger.info(f"Prometheus metrics server started on port {port}")
    except Exception as e:
        logger.error(f"Failed to start metrics server on port {port}: {e}")
        raise


def set_system_info(version: str, python_version: str) -> None:
    """Set system info metric.

    Args:
        version: Application version.
        python_version: Python version string.
    """
    if not _PROMETHEUS_AVAILABLE or SYSTEM_INFO is None:
        return
    SYSTEM_INFO.info(
        {
            "version": version,
            "python_version": python_version,
        }
    )


def record_module_load(module: str, duration: float) -> None:
    """Record module load time.

    Args:
        module: Module name.
        duration: Time taken to load in seconds.
    """
    if not _PROMETHEUS_AVAILABLE or MODULE_LOAD_TIME is None:
        return
    MODULE_LOAD_TIME.labels(module=module).observe(duration)


def set_module_status(module: str, status: int) -> None:
    """Set module status.

    Args:
        module: Module name.
        status: Status code (1=healthy, 0=degraded, -1=error).
    """
    if not _PROMETHEUS_AVAILABLE or MODULE_STATUS is None:
        return
    MODULE_STATUS.labels(module=module).set(status)


def record_request(module: str, endpoint: str, duration: float) -> None:
    """Record a request with latency.

    Args:
        module: Module name.
        endpoint: Endpoint or operation name.
        duration: Request duration in seconds.
    """
    if not _PROMETHEUS_AVAILABLE:
        return
    if REQUEST_COUNT is not None:
        REQUEST_COUNT.labels(module=module, endpoint=endpoint).inc()
    if REQUEST_LATENCY is not None:
        REQUEST_LATENCY.labels(module=module, endpoint=endpoint).observe(duration)


def record_error(module: str, error_type: str) -> None:
    """Record an error.

    Args:
        module: Module name.
        error_type: Type or class of error.
    """
    if not _PROMETHEUS_AVAILABLE or ERROR_COUNT is None:
        return
    ERROR_COUNT.labels(module=module, error_type=error_type).inc()
