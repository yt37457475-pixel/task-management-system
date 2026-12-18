# Task Management System

A Python-based task management application built using Object-Oriented Programming and Software Engineering principles, with persistent JSON storage.

## Features

- Add, view, update, and delete tasks.
- Mark tasks as completed.
- Search tasks by title.
- Filter tasks by completion status.
- Support multiple task types: Normal, Urgent, and Scheduled.
- Use Factory Pattern for task creation.
- Store tasks persistently using JSON.

## Project Structure

```text
task-management-system/
│
├── main.py
│
├── models/
│   ├── task.py
│   └── task_types.py
│
├── services/
│   └── task_service.py
│
├── storage/
│   └── json_storage.py
│
├── tests/
│   ├── test_task.py
│   ├── test_service.py
│   └── test_storage.py
│
├── data/
│   └── tasks.json  # Created locally when needed
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yt37457475-pixel/task-management-system.git
```

2. Navigate to the project directory:

```bash
cd task-management-system
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Follow the interactive menu to manage your tasks.

## Testing

Run the test suite:

```bash
python -m pytest -v
```

The project includes unit tests for task models, business logic, and JSON storage.

## Requirements

- Python 3.13+
- pytest