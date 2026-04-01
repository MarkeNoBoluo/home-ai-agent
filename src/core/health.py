"""
Health check system for Home AI Agent.

Provides:
- Health status enumeration (HEALTHY, DEGRADED, UNHEALTHY)
- Health check result dataclass
- System-wide health aggregation
- Module-level health reporting

Health checks are used by:
- Monitoring systems to verify system health
- systemd readiness notifications
- Admin endpoints for status reporting
"""

from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status levels.

    - HEALTHY: All systems operational
    - DEGRADED: Some systems impaired but functional
    - UNHEALTHY: Critical systems failing
    """

    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"


@dataclass
class HealthCheckResult:
    """Result of a health check.

    Attributes:
        status: Overall health status.
        message: Human-readable status message.
        timestamp: When the check was performed.
        details: Additional details about each component.
        duration_ms: Time taken to perform the check.
    """

    status: HealthStatus
    message: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    details: dict[str, Any] = field(default_factory=dict)
    duration_ms: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization.

        Returns:
            Dictionary representation of health check result.
        """
        return {
            "status": self.status.value,
            "message": self.message,
            "timestamp": self.timestamp.isoformat(),
            "details": self.details,
            "duration_ms": self.duration_ms,
        }

    def is_healthy(self) -> bool:
        """Check if system is healthy.

        Returns:
            True if status is HEALTHY.
        """
        return self.status == HealthStatus.HEALTHY


@dataclass
class ModuleHealthInfo:
    """Health information for a single module.

    Attributes:
        name: Module name.
        status: Module health status.
        message: Status message.
        metrics: Optional metrics data.
    """

    name: str
    status: HealthStatus
    message: str
    metrics: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary.

        Returns:
            Dictionary representation.
        """
        return {
            "name": self.name,
            "status": self.status.value,
            "message": self.message,
            "metrics": self.metrics,
        }


async def check_module_health(module: Any) -> ModuleHealthInfo:
    """Check health of a single module.

    Args:
        module: Module instance with get_health_status() method.

    Returns:
        Health information for the module.
    """
    name = getattr(module, "name", "unknown")
    version = getattr(module, "version", "unknown")

    try:
        if asyncio.iscoroutinefunction(module.get_health_status):
            health_data = await module.get_health_status()
        else:
            health_data = module.get_health_status()

        status_str = health_data.get("status", "unknown")

        if status_str == "healthy":
            status = HealthStatus.HEALTHY
        elif status_str == "degraded":
            status = HealthStatus.DEGRADED
        else:
            status = HealthStatus.UNHEALTHY

        return ModuleHealthInfo(
            name=name,
            status=status,
            message=health_data.get("message", ""),
            metrics=health_data.get("metrics", {}),
        )

    except Exception as e:
        logger.error(f"Health check failed for module {name}: {e}")
        return ModuleHealthInfo(
            name=name,
            status=HealthStatus.UNHEALTHY,
            message=f"Health check error: {str(e)}",
        )


async def check_system_health(
    modules: dict[str, Any],
    check_database: bool = True,
    check_memory: bool = True,
) -> HealthCheckResult:
    """Perform comprehensive system health check.

    Aggregates health status from all modules and system components.

    Args:
        modules: Dict of module name to module instance.
        check_database: Include database health check.
        check_memory: Include memory/health check.

    Returns:
        Aggregated health check result.
    """
    import time

    start = time.perf_counter()

    issues: list[str] = []
    module_healths: dict[str, Any] = {}
    healthy_count = 0
    degraded_count = 0
    unhealthy_count = 0

    # Check each module
    for name, module in modules.items():
        health = await check_module_health(module)
        module_healths[name] = health.to_dict()

        if health.status == HealthStatus.HEALTHY:
            healthy_count += 1
        elif health.status == HealthStatus.DEGRADED:
            degraded_count += 1
            issues.append(f"{name}: {health.message}")
        else:
            unhealthy_count += 1
            issues.append(f"{name}: {health.message}")

    # Determine overall status
    if unhealthy_count > 0:
        overall_status = HealthStatus.UNHEALTHY
        overall_message = f"{unhealthy_count} module(s) unhealthy: {'; '.join(issues)}"
    elif degraded_count > 0:
        overall_status = HealthStatus.DEGRADED
        overall_message = f"{degraded_count} module(s) degraded: {'; '.join(issues)}"
    else:
        overall_status = HealthStatus.HEALTHY
        overall_message = f"All {healthy_count} module(s) healthy"

    duration_ms = (time.perf_counter() - start) * 1000

    return HealthCheckResult(
        status=overall_status,
        message=overall_message,
        details={
            "modules": module_healths,
            "summary": {
                "healthy": healthy_count,
                "degraded": degraded_count,
                "unhealthy": unhealthy_count,
            },
        },
        duration_ms=duration_ms,
    )


def create_simple_health_response(status: HealthStatus, message: str) -> dict[str, Any]:
    """Create a simple health check response.

    For use in simple endpoints without full health check.

    Args:
        status: Health status.
        message: Status message.

    Returns:
        Health check dictionary.
    """
    return {
        "status": status.value,
        "message": message,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
