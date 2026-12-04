import os
import sqlite3
from pathlib import Path


def get_db_path():
    # Allow MYDAY_DB_PATH override for safe testing; default to ~/.local/share/myday/myday.db
    override = os.environ.get("MYDAY_DB_PATH")
    if override:
        db_path = Path(override).expanduser()
    else:
        db_path = Path.home() / ".local" / "share" / "myday" / "myday.db"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return db_path


def get_connection():
    return sqlite3.connect(get_db_path())
