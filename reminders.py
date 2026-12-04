from datetime import date, timedelta


# Create the Reminders table if it does not exist yet
def setup_reminders(con):
    con.execute("""
        CREATE TABLE IF NOT EXISTS Reminders (
            id INTEGER PRIMARY KEY,
            content TEXT NOT NULL,
            reminder_date TEXT NOT NULL,
            seen INTEGER NOT NULL DEFAULT 0
        )
    """)
    con.commit()


# Save a reminder scheduled N days from today (defaults to 1 = tomorrow)
def add_reminder(con, content, days_from_today=1):
    target_date = (date.today() + timedelta(days=days_from_today)).isoformat()
    con.execute(
        "INSERT INTO Reminders (content, reminder_date) VALUES (?, ?)",
        (content, target_date),
    )
    con.commit()
    print(f"Reminder saved for {target_date}.")


# Show all reminders scheduled for target_date (defaults to today)
def show_reminders(con, target_date=None):
    if target_date is None:
        target_date = date.today().isoformat()
    rows = con.execute(
        "SELECT id, content, seen FROM Reminders WHERE reminder_date = ? ORDER BY seen ASC, id ASC",
        (target_date,),
    ).fetchall()
    print(f"\n--- Reminders for Today ({target_date}) ---")
    if not rows:
        print("No reminders for this day.")
        return []
    # Number items 1, 2, 3... for this day while keeping the real DB id in rows
    for num, (rem_id, content, seen) in enumerate(rows, start=1):
        mark = "[X]" if seen == 1 else "[!]"
        print(f"{num}. {mark} {content}")
    return rows


# Mark a reminder as seen/acknowledged by its database ID
def ack_reminder(con, rem_id, display_num=None):
    if con.execute("UPDATE Reminders SET seen = 1 WHERE id = ?", (rem_id,)).rowcount == 0:
        print(f"No reminder found with ID {rem_id}.")
        return
    con.commit()
    label = display_num if display_num is not None else rem_id
    print(f"Reminder #{label} marked as seen.")
