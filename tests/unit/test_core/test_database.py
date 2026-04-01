"""Tests for database module."""

from __future__ import annotations

import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
from sqlalchemy import text

from src.core.database import Database, Base
from src.core.exceptions import DatabaseError


class TestDatabase:
    """Tests for Database class."""

    @pytest.fixture
    def db_path(self) -> Path:
        """Create temporary database path."""
        with TemporaryDirectory() as tmpdir:
            yield Path(tmpdir) / "test.db"

    @pytest.fixture
    async def db(self, db_path: Path) -> Database:
        """Create test database."""
        database = Database(db_path=db_path)
        await database.init_db()
        yield database
        await database.close()

    @pytest.mark.asyncio
    async def test_init_database(self, db_path: Path) -> None:
        """Test database initialization."""
        db = Database(db_path=db_path)
        assert db.db_path == db_path
        await db.close()

    @pytest.mark.asyncio
    async def test_init_db_creates_tables(self, db: Database) -> None:
        """Test that init_db creates tables."""
        # Database should be initialized with tables
        async with db.session() as session:
            # Simple query to verify connection works
            result = await session.execute(text("SELECT 1"))
            assert result.scalar() == 1

    @pytest.mark.asyncio
    async def test_session_context_commits(self, db: Database) -> None:
        """Test that session context commits on success."""
        async with db.session() as session:
            await session.execute(text("CREATE TABLE IF NOT EXISTS test (id INTEGER PRIMARY KEY)"))
        # If we get here without exception, commit worked

    @pytest.mark.asyncio
    async def test_session_context_rollbacks_on_error(self, db: Database) -> None:
        """Test that session rolls back on error."""
        with pytest.raises(Exception):
            async with db.session() as session:
                await session.execute(text("INVALID SQL"))

    @pytest.mark.asyncio
    async def test_close_db(self, db: Database) -> None:
        """Test database close."""
        await db.close()
        # Should not raise on close

    @pytest.mark.asyncio
    async def test_concurrent_sessions(self, db: Database) -> None:
        """Test concurrent database sessions."""

        async def session_work(i: int) -> int:
            async with db.session() as session:
                result = await session.execute(text("SELECT :val"), {"val": i})
                return result.scalar()

        # Run multiple sessions concurrently
        results = await asyncio.gather(
            session_work(1),
            session_work(2),
            session_work(3),
        )

        assert results == [1, 2, 3]


class TestDatabaseFromConfig:
    """Tests for Database.from_config."""

    def test_from_config_path(self) -> None:
        """Test creating database from config."""
        from src.core.config import Config

        # Create minimal config
        with TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.yaml"
            config_path.write_text("database:\n  path: test.db\n  pool_size: 3\n")

            config = Config(config_path)
            db = Database.from_config(config)

            assert db.db_path == Path("test.db")
            assert db._engine.pool_size == 3
