"""SQLite database management and per-module schema migrations."""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterator, Sequence

from myday.domain.models import utc_now_iso

MigrationFn = Callable[[sqlite3.Connection], None]


@dataclass(frozen=True, slots=True)
class Migration:
    """A versioned database migration step owned by a module."""

    version: int
    description: str
    apply: MigrationFn


class Database:
    """Lightweight SQLite wrapper with safe transactions and migration tracking."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_migration_table()

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        """Yield a configured SQLite connection inside a transaction."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _ensure_migration_table(self) -> None:
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    module TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    description TEXT NOT NULL,
                    applied_at TEXT NOT NULL,
                    PRIMARY KEY (module, version)
                )
                """
            )

    def apply_migrations(self, module_name: str, migrations: Sequence[Migration]) -> int:
        """Apply any unapplied migrations for a module in version order."""
        applied_count = 0
        ordered = sorted(migrations, key=lambda m: m.version)
        with self.connect() as conn:
            rows = conn.execute(
                "SELECT version FROM schema_migrations WHERE module = ?",
                (module_name,),
            ).fetchall()
            applied_versions = {int(row["version"]) for row in rows}

            for migration in ordered:
                if migration.version in applied_versions:
                    continue
                migration.apply(conn)
                conn.execute(
                    """
                    INSERT INTO schema_migrations (module, version, description, applied_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (module_name, migration.version, migration.description, utc_now_iso()),
                )
                applied_count += 1
        return applied_count
