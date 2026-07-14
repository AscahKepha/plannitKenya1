"""
core/database.py — Database connection setup.

This file creates:
- engine: the connection to SQLite
- SessionLocal: a factory for database sessions
- Base: the parent class all database table models inherit from
- get_session: used by API routes to get a DB session per request
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings


class Base(DeclarativeBase):
    """All SQLAlchemy models inherit from this."""


engine = create_engine(
    settings.database_url.replace("sqlite+aiosqlite", "sqlite"),
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def get_session() -> Generator[Session, None, None]:
    """Open a DB session for one request, then close it automatically."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def init_db() -> None:
    """Create all tables if they do not exist yet."""
    # Import models so SQLAlchemy knows which tables to create.
    from app.models import attendee, booking, event  # noqa: F401

    Base.metadata.create_all(bind=engine)
