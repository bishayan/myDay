from myday import daily_tasks, habits, reminders
from myday.db import get_connection


def main():
    con = get_connection()
    habits.setup_habits(con)
    reminders.setup_reminders(con)
    daily_tasks.setup_daily_tasks(con)

    reminders.show_reminders(con)  # Show today's reminders automatically on startup
    daily_tasks.show_daily_tasks(con)  # Show today's daily tasks automatically on startup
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
            habit_id = int(input("Enter habit ID to log: "))
            habits.log_habit(con, habit_id)
        elif choice == "3":
            habits.show_habits(con)
        elif choice == "4":
            content = input("Enter reminder: ").strip()
            if content:
                days = int(input("Enter number of days from today (0 for today): "))
                reminders.add_reminder(con, content, days)
        elif choice == "5":
            reminders.show_reminders(con)
        elif choice == "6":
            rows = reminders.show_reminders(con)
            if rows:
                pick = int(input("Enter reminder number to acknowledge: "))
                if 1 <= pick <= len(rows):
                    # Map displayed 1-based number back to the real database ID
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
                pick = int(input("Enter daily task number to complete: "))
                if 1 <= pick <= len(rows):
                    # Map displayed 1-based number back to the real database ID
                    real_id = rows[pick - 1][0]
                    daily_tasks.complete_daily_task(con, real_id, display_num=pick)
                else:
                    print("Invalid daily task number.")
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
    con.close()


if __name__ == "__main__":
    main()
