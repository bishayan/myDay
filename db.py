import os
import sqlite3
from pathlib import Path


# Return the SQLite database path (uses MYDAY_DB_PATH if set, else ~/.local/share/myday/myday_data.db)
def get_db_path():
    override = os.environ.get("MYDAY_DB_PATH")
    if override:
        db_path = Path(override).expanduser()
    else:
        db_path = Path.home() / ".local" / "share" / "myday" / "myday_data.db"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return db_path


# Open and return a SQLite connection to the database file
def get_connection():
    return sqlite3.connect(get_db_path())
