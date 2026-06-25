# Cajun's Intelligent Task Management System

A command-line task management application built with Python, demonstrating core Object-Oriented Programming principles and software design patterns.

---

## Features

- Create, update, delete, and complete tasks
- Four task types: Basic, Priority, Deadline, Recurring
- Filter and search tasks
- Quick-add tasks using a structured input format
- Activity log for all actions
- Dashboard view grouped by task type
- Data persistence using JSON

---

## Requirements

- Python 3.10+
- pytest (for running tests)

Install pytest:
"
pip install pytest
"

---

## Installation

1. Extract the project files
2. Make sure all files are in the same directory:
"
project/
├── Menu.py
├── taskmanager.py
├── tasks.py
├── Strategies.py
├── utilities.py
├── Exceptions.py
└── unittest.py
"

---

## Usage

Run the application:
"
python Menu.py
"

### Main Menu Options

| Option | Description |
|--------|-------------|
| 1 | Create a new task |
| 2 | List and filter tasks |
| 3 | Mark a task as complete |
| 4 | Delete a task |
| 5 | Quick add a task |
| 6 | Update a task |
| 7 | View activity log |
| 8 | View dashboard |
| 9 | Search tasks by title |
| 0 | Save and exit |

### Quick Add Format (Option 5)
"
title:"Task Name" due:2026-05-01
title:"Task Name" priority:high
title:"Task Name" interval:daily
title:"Task Name"
"

### Task Types

- **Basic** — simple task with title and optional notes
- **Priority** — includes priority level: "low", "medium", "high"
- **Deadline** — includes a deadline date in "YYYY-MM-DD" format
- **Recurring** — includes an interval: "daily", "weekly", "monthly"

---

## Running Tests

"
pytest unittest.py -v
"

---

## Data Persistence

Tasks are automatically saved to "data.json" and activity logs to "LogEntry.json" when exiting the application.