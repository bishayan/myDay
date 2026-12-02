"""Configuration and path resolution for myDay."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


def default_data_dir() -> Path:
    """Return the XDG-compliant data directory for myDay."""
    xdg_data = os.environ.get("XDG_DATA_HOME")
    base = Path(xdg_data) if xdg_data else Path.home() / ".local" / "share"
    return base / "myday"


def default_db_path() -> Path:
    """Return the SQLite database path, honoring MYDAY_DB_PATH if set."""
    override = os.environ.get("MYDAY_DB_PATH")
    if override:
        return Path(override).expanduser()
    return default_data_dir() / "myday.db"


@dataclass(frozen=True, slots=True)
class AppConfig:
    """Runtime configuration for myDay."""

    db_path: Path = field(default_factory=default_db_path)
    enabled_modules: tuple[str, ...] = ("reminders", "habits", "tasks")
