
# Command-Line Task Manager

A simple Python command-line application to manage daily tasks.

## Features
- Add new tasks
- View all tasks
- Filter tasks by status
- Filter tasks by due date
- Mark tasks as completed
- Store tasks in JSON format
- Automated testing using pytest

## Requirements
- Python 3
- pytest

## Installation

Install pytest:

```bash
py -m pip install pytest
```

## Usage

Add a task:

```bash
py task_manager.py add "Complete assignment" --due 2026-12-20
```

List tasks:

```bash
py task_manager.py list
```

Filter pending tasks:

```bash
py task_manager.py list --status pending
```

Filter by due date:

```bash
py task_manager.py list --due 2026-12-20
```

Complete a task:

```bash
py task_manager.py complete 1
```

## Run Tests

```bash
py -m pytest -v
```

## Author
Student Project
