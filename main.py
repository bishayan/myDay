import daily_tasks
import habits
import reminders
from db import get_connection


# Safely read an integer from input without crashing on letters or blank lines
def ask_int(prompt, default=None):
    raw = input(prompt).strip()
    if not raw and default is not None:
        return default
    try:
        return int(raw)
    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    con = get_connection()
    try:
        # Ensure all feature tables exist on startup
        habits.setup_habits(con)
        reminders.setup_reminders(con)
        daily_tasks.setup_daily_tasks(con)

        # Show today's reminders and tasks automatically when the app opens
        reminders.show_reminders(con)
        daily_tasks.show_daily_tasks(con)

        while True:
            print("\nmyDay - Habit, Reminder & Task Tracker")
            print("1. Add Habit")
            print("2. Log Habit")
            print("3. Show Habits")
            print("4. Add Reminder")
            print("5. Show Today's Reminders")
            print("6. Mark Reminder as done")
            print("7. Add Daily Task")
            print("8. Show Daily Tasks")
            print("9. Complete Daily Task")
            print("0. Exit")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                name = input("Enter habit name: ").strip()
                if name:
                    habits.add_habit(con, name)
            elif choice == "2":
                rows = habits.show_habits(con)
                if rows:
                    pick = ask_int("Enter habit number to log: ")
                    if pick is not None:
                        if 1 <= pick <= len(rows):
                            real_id = rows[pick - 1][0]
                            habits.log_habit(con, real_id, display_num=pick)
                        else:
                            print("Invalid habit number.")
            elif choice == "3":
                habits.show_habits(con)
            elif choice == "4":
                content = input("Enter reminder: ").strip()
                if content:
                    days = ask_int("Days from today (Enter = 1 for tomorrow, 0 = today): ", default=1)
                    if days is not None:
                        if days < 0:
                            print("Days cannot be negative.")
                        else:
                            reminders.add_reminder(con, content, days)
            elif choice == "5":
                reminders.show_reminders(con)
            elif choice == "6":
                rows = reminders.show_reminders(con)
                if rows:
                    pick = ask_int("Enter reminder number to acknowledge: ")
                    if pick is not None:
                        if 1 <= pick <= len(rows):
                            real_id = rows[pick - 1][0]
                            reminders.ack_reminder(con, real_id, display_num=pick)
                        else:
                            print("Invalid reminder number.")
            elif choice == "7":
                task = input("Enter daily task: ").strip()
                if task:
                    daily_tasks.add_daily_task(con, task)
            elif choice == "8":
                daily_tasks.show_daily_tasks(con)
            elif choice == "9":
                rows = daily_tasks.show_daily_tasks(con)
                if rows:
                    pick = ask_int("Enter daily task number to complete: ")
                    if pick is not None:
                        if 1 <= pick <= len(rows):
                            real_id = rows[pick - 1][0]
                            daily_tasks.complete_daily_task(con, real_id, display_num=pick)
                        else:
                            print("Invalid daily task number.")
            elif choice == "0":
                print("Exiting...")
                break
            else:
                print("Invalid choice. Please try again.")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting...")
    finally:
        # Always close the database connection cleanly, even on Ctrl+C
        con.close()


if __name__ == "__main__":
    main()
