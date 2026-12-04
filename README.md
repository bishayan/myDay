# myDay

A simple, modular personal tracker for **daily habits**, **next-day/future reminders**, and **daily tasks**—built in Python with SQLite.

## Current Structure

```text
myDay/
├── pyproject.toml               # Dependencies (typer, rich, pytest) & `myday` entrypoint
├── README.md
└── src/myday/
    ├── __init__.py
    ├── db.py                    # SQLite path resolution (~/.local/share/myday/myday.db or MYDAY_DB_PATH)
    ├── habits.py                # Habits + HabitLogs tables and functions
    ├── reminders.py             # Reminders table + per-day numbered display
    ├── daily_tasks.py           # Daily tasks table + per-day numbered display
    └── main.py                  # Interactive menu loop & startup summary
```

## Running `myDay`

```bash
uv run myday
```

*(To test safely without touching your personal database: `MYDAY_DB_PATH=/tmp/test.db uv run myday`.)*
