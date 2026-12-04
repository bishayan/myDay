# myDay

A simple, modular personal tracker for **daily habits**, **next-day/future reminders**, and **daily tasks**—built in Python with SQLite.

## Project Structure

```text
myDay/
├── db.py            # SQLite path (~/.local/share/myday/myday_data.db or MYDAY_DB_PATH)
├── habits.py        # Habits + HabitLogs tables and functions
├── reminders.py     # Reminders table + per-day numbered display
├── daily_tasks.py   # Daily tasks table + per-day numbered display
└── main.py          # Interactive menu loop & startup summary
```

## Running `myDay`

```bash
python3 main.py
```

*(To test safely without touching your personal database: `MYDAY_DB_PATH=/tmp/test.db python3 main.py`.)*
