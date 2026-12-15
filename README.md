# Task Management System

A Python application for managing tasks with persistent JSON storage.

## Features

- Add new tasks.
- View all tasks.
- Update existing tasks.
- Delete tasks.
- Mark tasks as completed.
- Search tasks.
- Filter tasks by completion status.
- Create different task types using Factory Pattern.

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

Follow the menu instructions to manage your tasks.

## Project Structure

```text
task-management-system/
|
|-- task_manager/
|   |-- __init__.py
|   |-- tasks.py
|   |-- storage.py
|
|-- tests/
|   |-- test_tasks.py
|
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

### File Description

- `main.py`: Application entry point.
- `task_manager/tasks.py`: Task management logic.
- `task_manager/storage.py`: JSON data storage.
- `tests/test_tasks.py`: Unit tests.
- `requirements.txt`: Project dependencies.

## Requirements

- Python 3.13+
- pytest

## Testing

Run the tests using:

```bash
python -m pytest -v
```

All tests should pass successfully.