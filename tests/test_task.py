import pytest

from models.task import Task
from models.task_types import (
    NormalTask,
    UrgentTask,
    ScheduledTask,
    TaskFactory
)


def test_task_to_dict():
    task = Task(1, "Learn Python", "Study OOP")

    data = task.to_dict()

    assert data["id"] == 1
    assert data["title"] == "Learn Python"
    assert data["completed"] is False
    assert data["priority"] == "Normal"


def test_task_from_dict():
    data = {
        "id": 1,
        "title": "Learn Python",
        "description": "Study OOP",
        "completed": False,
        "priority": "High"
    }

    task = Task.from_dict(data)

    assert task.title == "Learn Python"
    assert task.priority == "High"


def test_task_factory():
    normal = TaskFactory.create_task(
        "normal", 1, "Task 1", "Description"
    )

    urgent = TaskFactory.create_task(
        "urgent", 2, "Task 2", "Description"
    )

    scheduled = TaskFactory.create_task(
        "scheduled", 3, "Task 3", "Description"
    )

    assert isinstance(normal, NormalTask)
    assert isinstance(urgent, UrgentTask)
    assert isinstance(scheduled, ScheduledTask)

    assert normal.priority == "Normal"
    assert urgent.priority == "High"
    assert scheduled.priority == "Scheduled"


def test_factory_invalid_type():
    with pytest.raises(ValueError):
        TaskFactory.create_task(
            "unknown", 1, "Task", "Description"
        )