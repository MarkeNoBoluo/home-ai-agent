"""
ORM models for Home AI Agent.

Models are organized by feature area:
- Core: SystemState, UserPreference (Phase 1)
- Voice: ConversationSession, VoiceCommand (Phase 2)
- Memory: MemoryEntry, PersonaConfig (Phase 3)
- IoT: IoTDevice, DeviceState, AutomationScene (Phase 5)
- Vision: SecurityEvent, CameraConfig (Phase 6)

All models use SQLAlchemy 2.x async-compatible patterns.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    Boolean,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.database import Base


# =============================================================================
# Core Models (Phase 1)
# =============================================================================


class SystemState(Base):
    """System state tracking for health monitoring.

    Stores current system status, last boot time, and operational metrics.
    Single row table - use for tracking, not frequent updates.
    """

    __tablename__ = "system_state"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    key: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    value: Mapped[str] = mapped_column(String(1000))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<SystemState(key='{self.key}', value='{self.value}')>"


class UserPreference(Base):
    """User preference key-value storage.

    Stores user-configurable preferences as key-value pairs.
    Used for settings that don't fit other models.
    """

    __tablename__ = "user_preferences"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    key: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    value: Mapped[str] = mapped_column(String(1000))
    value_type: Mapped[str] = mapped_column(String(20), default="string")
    category: Mapped[str] = mapped_column(String(50), default="general")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<UserPreference(key='{self.key}', value='{self.value}')>"


# =============================================================================
# Voice Models (Phase 2)
# =============================================================================


class ConversationSession(Base):
    """Voice conversation session tracking.

    Stores session metadata for multi-turn conversations.
    """

    __tablename__ = "conversation_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    session_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    ended_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    context_data: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    commands: Mapped[list[VoiceCommand]] = relationship(
        "VoiceCommand", back_populates="session", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<ConversationSession(id={self.id}, active={self.is_active})>"


class VoiceCommand(Base):
    """Individual voice command within a session.

    Stores transcription, response, and metadata.
    """

    __tablename__ = "voice_commands"
    __table_args__ = (Index("ix_voice_commands_session_created", "session_id", "created_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    session_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("conversation_sessions.id"), nullable=False
    )
    transcription: Mapped[str] = mapped_column(Text, nullable=False)
    response: Mapped[str | None] = mapped_column(Text, nullable=True)
    intent: Mapped[str | None] = mapped_column(String(100), nullable=True)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    processing_time_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    session: Mapped[ConversationSession] = relationship(
        "ConversationSession", back_populates="commands"
    )

    def __repr__(self) -> str:
        return f"<VoiceCommand(id={self.id}, intent='{self.intent}')>"


# =============================================================================
# Memory Models (Phase 3)
# =============================================================================


class MemoryEntry(Base):
    """Long-term memory entry with semantic metadata.

    Stores user memories, facts, and context for retrieval.
    """

    __tablename__ = "memory_entries"
    __table_args__ = (
        Index("ix_memory_entries_priority", "importance", "created_at"),
        Index("ix_memory_entries_user", "user_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[str] = mapped_column(String(100), default="default_user")
    category: Mapped[str] = mapped_column(String(50), default="general")
    content: Mapped[str] = mapped_column(Text, nullable=False)
    embedding: Mapped[list[float] | None] = mapped_column(JSON, nullable=True)
    importance: Mapped[int] = mapped_column(Integer, default=5)  # 1-10 scale
    last_accessed: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    access_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<MemoryEntry(id={self.id}, category='{self.category}')>"


class PersonaConfig(Base):
    """AI persona configuration.

    Stores customizable AI assistant personality settings.
    """

    __tablename__ = "persona_configs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), default="Assistant")
    personality: Mapped[dict] = mapped_column(JSON, default=dict)
    speaking_style: Mapped[str] = mapped_column(String(50), default="friendly")
    response_tone: Mapped[str] = mapped_column(String(50), default="casual")
    custom_greetings: Mapped[list[str]] = mapped_column(JSON, default=list)
    custom_farewells: Mapped[list[str]] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<PersonaConfig(name='{self.name}')>"


# =============================================================================
# IoT Models (Phase 5)
# =============================================================================


class IoTDevice(Base):
    """IoT device registry.

    Stores device metadata and connection info.
    """

    __tablename__ = "iot_devices"
    __table_args__ = (Index("ix_iot_devices_protocol", "protocol"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    device_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    protocol: Mapped[str] = mapped_column(
        String(50), nullable=False
    )  # mqtt, homekit, zigbee, mihome
    manufacturer: Mapped[str | None] = mapped_column(String(100), nullable=True)
    model: Mapped[str | None] = mapped_column(String(100), nullable=True)
    firmware_version: Mapped[str | None] = mapped_column(String(50), nullable=True)
    location: Mapped[str | None] = mapped_column(String(100), nullable=True)
    device_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    discovered_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_seen: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    states: Mapped[list[DeviceState]] = relationship(
        "DeviceState", back_populates="device", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<IoTDevice(id='{self.device_id}', name='{self.name}')>"


class DeviceState(Base):
    """IoT device state history.

    Tracks device state changes over time.
    """

    __tablename__ = "device_states"
    __table_args__ = (Index("ix_device_states_device_time", "device_id", "recorded_at"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    device_id: Mapped[int] = mapped_column(Integer, ForeignKey("iot_devices.id"), nullable=False)
    state: Mapped[dict] = mapped_column(JSON, nullable=False)  # {power: on, brightness: 80}
    recorded_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    device: Mapped[IoTDevice] = relationship("IoTDevice", back_populates="states")

    def __repr__(self) -> str:
        return f"<DeviceState(device_id={self.device_id}, state={self.state})>"


class AutomationScene(Base):
    """Automation scene configuration.

    Stores multi-device automation scenes.
    """

    __tablename__ = "automation_scenes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    scene_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    actions: Mapped[list[dict]] = mapped_column(
        JSON, nullable=False
    )  # [{device_id, action, params}]
    trigger_condition: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    last_triggered: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    trigger_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<AutomationScene(name='{self.name}')>"


# =============================================================================
# Vision Models (Phase 6)
# =============================================================================


class SecurityEvent(Base):
    """Security camera event log.

    Stores detected events with metadata.
    """

    __tablename__ = "security_events"
    __table_args__ = (
        Index("ix_security_events_camera_time", "camera_id", "detected_at"),
        Index("ix_security_events_type", "event_type"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    camera_id: Mapped[str] = mapped_column(String(100), nullable=False)
    event_type: Mapped[str] = mapped_column(String(50), nullable=False)  # motion, presence, absence
    confidence: Mapped[float] = mapped_column(Float, nullable=False)
    image_path: Mapped[str | None] = mapped_column(String(500), nullable=True)
    detected_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    location: Mapped[str | None] = mapped_column(String(100), nullable=True)
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    acknowledged: Mapped[bool] = mapped_column(Boolean, default=False)
    acknowledged_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    def __repr__(self) -> str:
        return f"<SecurityEvent(type='{self.event_type}', camera='{self.camera_id}')>"


class CameraConfig(Base):
    """Camera configuration storage.

    Stores camera device settings and calibration.
    """

    __tablename__ = "camera_configs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    camera_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    device_path: Mapped[str | None] = mapped_column(String(200), nullable=True)
    stream_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    resolution: Mapped[str] = mapped_column(String(20), default="1920x1080")
    fps: Mapped[int] = mapped_column(Integer, default=30)
    detection_config: Mapped[dict] = mapped_column(JSON, default=dict)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<CameraConfig(id='{self.camera_id}', name='{self.name}')>"
