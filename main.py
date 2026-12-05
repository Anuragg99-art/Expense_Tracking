"""Simple command-line interface for the Student Task Tracker."""
from database import (
    create_table, add_task, get_tasks, mark_task_complete,
    delete_task, get_summary
)
from datetime import date

DB_NAME = "student_tasks.db"

def add_task_screen():
    print("\n--- Add a new task ---")
    title = input("Task title: ").strip()
    subject = input("Subject/course: ").strip()
    due_date = input("Due date (YYYY-MM-DD): ").strip()
    priority = input("Priority (Low/Medium/High): ").strip().title()

    try:
        task_id = add_task(title, subject, due_date, priority, DB_NAME)
        print(f"Task added successfully. Task ID: {task_id}")
    except ValueError as error:
        print(f"Could not add task: {error}")

def view_tasks_screen():
    tasks = get_tasks(DB_NAME)
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n--- Your tasks ---")
    print(f"{'ID':<5} {'Title':<25} {'Subject':<16} {'Due date':<12} {'Priority':<9} {'Status':<10}")
    print("-" * 82)
    for task in tasks:
        print(
            f"{task['id']:<5} {task['title'][:24]:<25} "
            f"{task['subject'][:15]:<16} {task['due_date']:<12} "
            f"{task['priority']:<9} {task['status']:<10}"
        )

def complete_task_screen():
    try:
        task_id = int(input("Enter the task ID to mark complete: "))
        if mark_task_complete(task_id, DB_NAME):
            print("Task marked as completed.")
        else:
            print("No task found with that ID.")
    except ValueError:
        print("Please enter a valid task ID.")

def delete_task_screen():
    try:
        task_id = int(input("Enter the task ID to delete: "))
        if delete_task(task_id, DB_NAME):
            print("Task deleted.")
        else:
            print("No task found with that ID.")
    except ValueError:
        print("Please enter a valid task ID.")

def summary_screen():
    summary = get_summary(DB_NAME)
    print("\n--- Task Summary ---")
    print(f"Total tasks     : {summary['total']}")
    print(f"Pending tasks   : {summary['pending']}")
    print(f"Completed tasks : {summary['completed']}")
    print(f"Overdue tasks   : {summary['overdue']}")

def main():
    create_table(DB_NAME)

    while True:
        print("\n========== STUDENT TASK TRACKER ==========")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as completed")
        print("4. Delete a task")
        print("5. View task summary")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task_screen()
        elif choice == "2":
            view_tasks_screen()
        elif choice == "3":
            complete_task_screen()
        elif choice == "4":
            delete_task_screen()
        elif choice == "5":
            summary_screen()
        elif choice == "6":
            print("Good luck with your work!")
            break
        else:
            print("Invalid choice. Please choose 1 to 6.")

if __name__ == "__main__":
    main()
