"""
Async database manager using SQLAlchemy 2.x with aiosqlite.

Provides:
- Connection pooling with configurable pool size
- Async session context manager
- Automatic table creation from models
- SQLite PRAGMA optimization
- Graceful shutdown
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from pathlib import Path
from typing import TYPE_CHECKING, AsyncGenerator

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

if TYPE_CHECKING:
    from src.core.config import Config

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    """Base class for all ORM models."""

    pass


class Database:
    """Async database manager with connection pooling.

    Args:
        db_path: Path to SQLite database file.
        pool_size: Connection pool size (default 5 for single-user).
        echo: If True, log all SQL statements.
    """

    def __init__(
        self,
        db_path: Path,
        pool_size: int = 5,
        echo: bool = False,
    ) -> None:
        """Initialize database connection."""
        self.db_path = db_path
        self._engine: AsyncEngine | None = None
        self._session_factory: async_sessionmaker[AsyncSession] | None = None

        # Create parent directory if needed
        db_path.parent.mkdir(parents=True, exist_ok=True)

        # Create async engine
        self._engine = create_async_engine(
            f"sqlite+aiosqlite:///{db_path}",
            pool_size=pool_size,
            pool_pre_ping=True,  # Verify connections before use
            echo=echo,
        )

        # Create session factory
        self._session_factory = async_sessionmaker(
            self._engine,
            expire_on_commit=False,
            class_=AsyncSession,
        )

        logger.info(f"Database initialized: {db_path}")

    @classmethod
    def from_config(cls, config: Config) -> Database:
        """Create database from configuration.

        Args:
            config: Application configuration.

        Returns:
            Database instance.
        """
        db_path = Path(config.get("database.path", "data/database.db"))
        pool_size = config.get("database.pool_size", 5)
        return cls(db_path=db_path, pool_size=pool_size)

    async def _set_pragmas(self) -> None:
        """Set SQLite PRAGMAs for optimal performance."""
        if not self._engine:
            return

        async with self._engine.begin() as conn:
            # WAL mode for better concurrency
            await conn.execute(text("PRAGMA journal_mode=WAL"))
            # Normal synchronous (balanced safety/speed)
            await conn.execute(text("PRAGMA synchronous=NORMAL"))
            # 64MB cache
            await conn.execute(text("PRAGMA cache_size=-64000"))
            # Enable foreign key constraints
            await conn.execute(text("PRAGMA foreign_keys=ON"))
            # Temp tables in memory
            await conn.execute(text("PRAGMA temp_store=MEMORY"))

            logger.debug("SQLite PRAGMAs applied")

    async def init_db(self) -> None:
        """Create all tables from models.

        Also applies PRAGMA settings.
        """
        await self._set_pragmas()

        if not self._engine:
            raise RuntimeError("Database not initialized")

        async with self._engine.begin() as conn:
            # Import models to register them with Base
            from src.core import models  # noqa: F401

            await conn.run_sync(Base.metadata.create_all)

        logger.info("Database tables created")

    @asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """Provide a transactional scope for database operations.

        Usage:
            async with db.session() as session:
                result = await session.execute(select(User))
                users = result.scalars().all()

        Yields:
            AsyncSession instance.

        Raises:
            RuntimeError: If database not initialized.
        """
        if not self._session_factory:
            raise RuntimeError("Database not initialized")

        session = self._session_factory()
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

    async def close(self) -> None:
        """Dispose of the database engine.

        Call this during application shutdown.
        """
        if self._engine:
            await self._engine.dispose()
            self._engine = None
            self._session_factory = None
            logger.info("Database closed")


# Global database instance
_db: Database | None = None


def get_db() -> Database:
    """Get the global database instance.

    Returns:
        Database instance.

    Raises:
        RuntimeError: If database not initialized.
    """
    if _db is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    return _db


async def init_db(config: Config) -> Database:
    """Initialize the global database.

    Args:
        config: Application configuration.

    Returns:
        Initialized database instance.
    """
    global _db
    _db = Database.from_config(config)
    await _db.init_db()
    return _db


async def close_db() -> None:
    """Close the global database."""
    global _db
    if _db:
        await _db.close()
        _db = None
