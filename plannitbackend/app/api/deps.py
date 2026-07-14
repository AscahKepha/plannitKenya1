"""api/deps.py — Shared dependencies injected into route handlers."""

from app.core.database import get_session

__all__ = ["get_session"]
