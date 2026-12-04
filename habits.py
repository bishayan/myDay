from datetime import date


# Create the Habits and HabitLogs tables if they do not exist yet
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


# Insert a new daily habit into the Habits table
def add_habit(con, name):
    con.execute("INSERT INTO Habits (name) VALUES (?)", (name,))
    con.commit()
    print(f"Added habit: {name}")


# Record today's date in HabitLogs (ignores duplicate logs on the same day)
def log_habit(con, habit_id, display_num=None):
    exists = con.execute("SELECT 1 FROM Habits WHERE id = ?", (habit_id,)).fetchone()
    if exists is None:
        print(f"No habit found with ID {habit_id}.")
        return
    today = date.today().isoformat()
    con.execute(
        "INSERT OR IGNORE INTO HabitLogs (habit_id, log_date) VALUES (?, ?)",
        (habit_id, today),
    )
    con.commit()
    label = display_num if display_num is not None else habit_id
    print(f"Habit #{label} logged for {today}.")


# Display all habits numbered 1, 2, 3... with [X] if done today or [ ] if pending
def show_habits(con):
    today = date.today().isoformat()
    habits = con.execute("SELECT id, name FROM Habits ORDER BY id ASC").fetchall()
    done_rows = con.execute(
        "SELECT habit_id FROM HabitLogs WHERE log_date = ?", (today,)
    ).fetchall()
    done_habits = {row[0] for row in done_rows}
    print(f"\n--- Daily Habits ({today}) ---")
    if not habits:
        print("No habits yet.")
        return []
    for num, (habit_id, name) in enumerate(habits, start=1):
        mark = "[X]" if habit_id in done_habits else "[ ]"
        print(f"{num}. {mark} {name}")
    return habits
