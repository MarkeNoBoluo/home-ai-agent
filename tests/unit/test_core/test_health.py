"""Tests for health check system."""

import pytest

from src.core.health import (
    HealthStatus,
    HealthCheckResult,
    ModuleHealthInfo,
    check_system_health,
    create_simple_health_response,
)


class TestHealthStatus:
    """Tests for HealthStatus enum."""

    def test_health_status_values(self) -> None:
        """Test HealthStatus enum values."""
        assert HealthStatus.HEALTHY.value == "healthy"
        assert HealthStatus.DEGRADED.value == "degraded"
        assert HealthStatus.UNHEALTHY.value == "unhealthy"


class TestHealthCheckResult:
    """Tests for HealthCheckResult dataclass."""

    def test_create_result(self) -> None:
        """Test creating a health check result."""
        result = HealthCheckResult(
            status=HealthStatus.HEALTHY,
            message="All systems operational",
        )

        assert result.status == HealthStatus.HEALTHY
        assert result.message == "All systems operational"
        assert result.timestamp is not None
        assert result.details == {}

    def test_to_dict(self) -> None:
        """Test converting to dictionary."""
        result = HealthCheckResult(
            status=HealthStatus.HEALTHY,
            message="OK",
        )

        d = result.to_dict()

        assert d["status"] == "healthy"
        assert d["message"] == "OK"
        assert "timestamp" in d
        assert "details" in d

    def test_is_healthy(self) -> None:
        """Test is_healthy method."""
        healthy = HealthCheckResult(status=HealthStatus.HEALTHY, message="OK")
        unhealthy = HealthCheckResult(status=HealthStatus.UNHEALTHY, message="Bad")

        assert healthy.is_healthy() is True
        assert unhealthy.is_healthy() is False


class TestModuleHealthInfo:
    """Tests for ModuleHealthInfo dataclass."""

    def test_create_module_health(self) -> None:
        """Test creating module health info."""
        health = ModuleHealthInfo(
            name="test_module",
            status=HealthStatus.HEALTHY,
            message="Running",
        )

        assert health.name == "test_module"
        assert health.status == HealthStatus.HEALTHY

    def test_to_dict(self) -> None:
        """Test converting to dictionary."""
        health = ModuleHealthInfo(
            name="test",
            status=HealthStatus.HEALTHY,
            message="OK",
            metrics={"requests": 100},
        )

        d = health.to_dict()

        assert d["name"] == "test"
        assert d["status"] == "healthy"
        assert d["metrics"]["requests"] == 100


class MockModule:
    """Mock module for testing."""

    def __init__(self, name: str, healthy: bool = True) -> None:
        self._name = name
        self._healthy = healthy

    @property
    def name(self) -> str:
        return self._name

    @property
    def version(self) -> str:
        return "1.0.0"

    def get_health_status(self) -> dict:
        if self._healthy:
            return {"status": "healthy", "message": "OK"}
        else:
            return {"status": "unhealthy", "message": "Error"}


@pytest.mark.asyncio
class TestCheckSystemHealth:
    """Tests for check_system_health function."""

    async def test_all_healthy(self) -> None:
        """Test system with all healthy modules."""
        modules = {
            "mod1": MockModule("mod1", healthy=True),
            "mod2": MockModule("mod2", healthy=True),
        }

        result = await check_system_health(modules)

        assert result.status == HealthStatus.HEALTHY
        assert "2 module(s) healthy" in result.message

    async def test_one_degraded(self) -> None:
        """Test system with one degraded module."""
        modules = {
            "mod1": MockModule("mod1", healthy=True),
            "mod2": MockModule("mod2", healthy=False),
        }

        result = await check_system_health(modules)

        assert result.status == HealthStatus.DEGRADED
        assert "1 module(s) degraded" in result.message

    async def test_one_unhealthy(self) -> None:
        """Test system with one unhealthy module."""
        modules = {
            "mod1": MockModule("mod1", healthy=True),
            "mod2": MockModule("mod2", healthy=False),
        }

        result = await check_system_health(modules)

        # Unhealthy takes priority over degraded
        assert result.status == HealthStatus.UNHEALTHY

    async def test_empty_modules(self) -> None:
        """Test with no modules."""
        result = await check_system_health({})

        assert result.status == HealthStatus.HEALTHY
        assert "0 module(s) healthy" in result.message


class TestCreateSimpleHealthResponse:
    """Tests for create_simple_health_response function."""

    def test_create_response(self) -> None:
        """Test creating simple health response."""
        response = create_simple_health_response(
            HealthStatus.HEALTHY,
            "OK",
        )

        assert response["status"] == "healthy"
        assert response["message"] == "OK"
        assert "timestamp" in response
