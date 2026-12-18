import json
import pytest

from storage.json_storage import JSONStorage


def test_save_and_load_tasks(tmp_path):
    storage = JSONStorage()
    storage.FILE_PATH = tmp_path / "tasks.json"

    tasks = [
        {
            "id": 1,
            "title": "Learn Python",
            "description": "Study OOP",
            "completed": False,
            "priority": "Normal"
        }
    ]

    storage.save_tasks(tasks)

    loaded_tasks = storage.load_tasks()

    assert loaded_tasks == tasks


def test_load_missing_file(tmp_path):
    storage = JSONStorage()
    storage.FILE_PATH = tmp_path / "missing.json"

    assert storage.load_tasks() == []


def test_load_invalid_json(tmp_path):
    storage = JSONStorage()
    storage.FILE_PATH = tmp_path / "invalid.json"

    storage.FILE_PATH.write_text(
        "{invalid json}",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        storage.load_tasks()