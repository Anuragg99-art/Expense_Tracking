"""SQLite database functions for the Student Task Tracker."""
import sqlite3
from datetime import date, datetime

def connect(db_name="student_tasks.db"):
    return sqlite3.connect(db_name)

def create_table(db_name="student_tasks.db"):
    with connect(db_name) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT NOT NULL,
                due_date TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending'
            )
        """)

def add_task(title, subject, due_date, priority, db_name="student_tasks.db"):
    title = title.strip()
    subject = subject.strip()
    priority = priority.strip().title()

    if not title or not subject:
        raise ValueError("Task title and subject cannot be empty.")

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must use YYYY-MM-DD format.")

    if priority not in ["Low", "Medium", "High"]:
        raise ValueError("Priority must be Low, Medium, or High.")

    with connect(db_name) as connection:
        cursor = connection.execute("""
            INSERT INTO tasks (title, subject, due_date, priority)
            VALUES (?, ?, ?, ?)
        """, (title, subject, due_date, priority))
        return cursor.lastrowid

def get_tasks(db_name="student_tasks.db"):
    with connect(db_name) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute("""
            SELECT id, title, subject, due_date, priority, status
            FROM tasks
            ORDER BY due_date ASC, id ASC
        """).fetchall()
        return [dict(row) for row in rows]

def mark_task_complete(task_id, db_name="student_tasks.db"):
    with connect(db_name) as connection:
        cursor = connection.execute("""
            UPDATE tasks
            SET status = 'Completed'
            WHERE id = ? AND status = 'Pending'
        """, (task_id,))
        return cursor.rowcount > 0

def delete_task(task_id, db_name="student_tasks.db"):
    with connect(db_name) as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?", (task_id,)
        )
        return cursor.rowcount > 0

def get_summary(db_name="student_tasks.db"):
    today = date.today().isoformat()

    with connect(db_name) as connection:
        rows = connection.execute("""
            SELECT status, COUNT(*) AS task_count
            FROM tasks
            GROUP BY status
        """).fetchall()

        counts = {"Pending": 0, "Completed": 0}
        for status, task_count in rows:
            counts[status] = task_count

        overdue_row = connection.execute("""
            SELECT COUNT(*)
            FROM tasks
            WHERE status = 'Pending' AND due_date < ?
        """, (today,)).fetchone()

        total = counts["Pending"] + counts["Completed"]

        return {
            "total": total,
            "pending": counts["Pending"],
            "completed": counts["Completed"],
            "overdue": overdue_row[0]
        }
