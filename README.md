# Student Task Tracker

A small Python + SQLite application that helps students organize coursework, assignments, and deadlines.

## Features

- Add tasks with a subject, due date, and priority.
- View all tasks, ordered by due date.
- Mark pending tasks as completed.
- Delete tasks.
- View a summary of total, pending, completed, and overdue tasks.
- Validate task details before saving them.
- Store tasks permanently in a local SQLite database.

## Technologies and concepts

- Python: functions, loops, conditionals, input validation, exceptions, modules.
- SQLite: local relational database.
- SQL: CREATE TABLE, INSERT, SELECT, UPDATE, DELETE, WHERE, ORDER BY, GROUP BY, COUNT.
- Data structures: lists and dictionaries.
- Testing: Python `unittest`.

No third-party packages are required.

## Run on Windows

Open this folder in VS Code and run:

```powershell
python --version
python main.py
```

If `python` is not recognized, try `python3 main.py`.

The database file `student_tasks.db` is created automatically when the program starts.

## Run tests

```powershell
python -m unittest test_tracker -v
```

## Database table

The application uses one table named `tasks`:

| Column | Meaning |
|---|---|
| id | Unique task ID (primary key) |
| title | Task or assignment name |
| subject | Course or subject |
| due_date | Deadline in YYYY-MM-DD format |
| priority | Low, Medium, or High |
| status | Pending or Completed |

## How the project works

`main.py` displays the menu and collects user input. It calls functions from `database.py`. `database.py` validates the input and runs SQL statements against the SQLite database. The results are returned to `main.py` for display.

## Possible future improvements

- Edit an existing task.
- Filter tasks by subject or priority.
- Export tasks to CSV.
- Add a simple graphical dashboard.

## CV description

**Student Task Tracker | Python, SQLite, SQL**
- Developed a command-line task management application using Python and SQLite to organize assignments and academic deadlines.
- Implemented CRUD operations and SQL queries for task storage, retrieval, status updates, and summary reporting.
- Added input validation, priority classification, and overdue-task tracking.
- Used Python lists and dictionaries to process and display database records.
