import json
from pathlib import Path
FILE_PATH = Path(__file__).resolve().parent.parent / "tasks.json"


def save_tasks(tasks):
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(tasks, file, indent=4)

    except OSError as error:
        raise OSError(f"Failed to save tasks: {error}") from error


def load_tasks():
    try:
        with open(FILE_PATH, "r") as file:
            tasks = json.load(file)

        return tasks

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("The tasks.json file contains invalid JSON.")