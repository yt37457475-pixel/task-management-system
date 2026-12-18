import json
from pathlib import Path


class JSONStorage:

    FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.json"

    def save_tasks(self, tasks: list[dict]) -> None:
        self.FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.FILE_PATH, "w", encoding="utf-8") as file:
                json.dump(tasks, file, indent=4, ensure_ascii=False)

        except OSError as error:
            raise OSError(f"Failed to save tasks: {error}") from error

    def load_tasks(self) -> list[dict]:
        try:
            with open(self.FILE_PATH, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError as error:
            raise ValueError("The tasks.json file contains invalid JSON.") from error