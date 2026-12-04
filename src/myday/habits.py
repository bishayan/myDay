from datetime import date


def setup_habits(con):
    con.execute("""
    CREATE TABLE IF NOT EXISTS Habits (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
    """)
    con.execute("""
    CREATE TABLE IF NOT EXISTS HabitLogs (
        habit_id INTEGER NOT NULL,
        log_date TEXT NOT NULL,
        PRIMARY KEY (habit_id, log_date)
    )
    """)
    con.commit()


def add_habit(con, name):
    con.execute(
        """
        INSERT INTO Habits (name)
        VALUES (?)""",
        (name,),
    )
    con.commit()


def log_habit(con, habit_id):
    today = date.today().isoformat()
    con.execute(
        "INSERT OR IGNORE INTO HabitLogs (habit_id, log_date) VALUES (?, ?)",
        (habit_id, today),
    )
    con.commit()


def show_habits(con):
    today = date.today().isoformat()
    habits = con.execute("SELECT id, name FROM Habits").fetchall()
    done_rows = con.execute(
        "SELECT habit_id FROM HabitLogs WHERE log_date = ?", (today,)
    ).fetchall()
    done_habits = {row[0] for row in done_rows}
    if not habits:
        print("No habits yet.")
        return
    for habit_id, name in habits:
        mark = "[X]" if habit_id in done_habits else "[ ]"
        print(f"{habit_id}. {mark} {name}")
