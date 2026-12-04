from datetime import date


# Create the daily_tasks table if it does not exist yet
def setup_daily_tasks(con):
    con.execute("""
        CREATE TABLE IF NOT EXISTS daily_tasks (
            id INTEGER PRIMARY KEY,
            task TEXT NOT NULL,
            task_date TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
    """)
    con.commit()


# Add a new task scoped to today's date
def add_daily_task(con, task):
    today = date.today().isoformat()
    con.execute(
        "INSERT INTO daily_tasks (task, task_date) VALUES (?, ?)",
        (task, today),
    )
    con.commit()
    print(f"Daily task added for {today}.")


# Show all tasks for today, numbered 1, 2, 3...
def show_daily_tasks(con):
    today = date.today().isoformat()
    rows = con.execute(
        "SELECT id, task, completed FROM daily_tasks WHERE task_date = ? ORDER BY completed ASC, id ASC",
        (today,),
    ).fetchall()
    print(f"\n--- Daily Tasks for Today ({today}) ---")
    if not rows:
        print("No daily tasks for today.")
        return []
    # Number tasks 1, 2, 3... for today while keeping the real DB id in rows
    for num, (task_id, task, completed) in enumerate(rows, start=1):
        mark = "[X]" if completed == 1 else "[ ]"
        print(f"{num}. {mark} {task}")
    return rows


# Mark a daily task as completed by its database ID
def complete_daily_task(con, task_id, display_num=None):
    if con.execute("UPDATE daily_tasks SET completed = 1 WHERE id = ?", (task_id,)).rowcount == 0:
        print(f"No daily task found with ID {task_id}.")
        return
    con.commit()
    label = display_num if display_num is not None else task_id
    print(f"Daily task #{label} marked as completed.")
