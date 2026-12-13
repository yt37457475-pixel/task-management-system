import pytest
from task_manager import tasks


@pytest.fixture
def mock_tasks(monkeypatch):
    saved_data = []

    monkeypatch.setattr(tasks, "load_tasks", lambda: [])

    monkeypatch.setattr(
        tasks,
        "save_tasks",
        lambda data: saved_data.extend(data)
    )

    return saved_data


def test_add_task(mock_tasks):
    saved_data, initial_tasks = mock_tasks

    tasks.add_task("Learn Python", "Study Pytest")

    assert len(saved_data) == 3
    assert saved_data[2]["title"] == "Learn Python"
    assert saved_data[2]["completed"] is False


def test_add_task_empty_title(mock_tasks):
    with pytest.raises(ValueError):
        tasks.add_task("", "Study Python")



@pytest.fixture
def mock_tasks(monkeypatch):
    saved_data = []

    initial_tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "description": "Study basics",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn Pytest",
        "description": "Study testing",
        "completed": False
    }
]

    monkeypatch.setattr(
        tasks,
        "load_tasks",
        lambda: initial_tasks.copy()
    )

    monkeypatch.setattr(
        tasks,
        "save_tasks",
        lambda data: saved_data.extend(data)
    )

    return saved_data, initial_tasks



def test_update_task(mock_tasks):
    saved_data, initial_tasks = mock_tasks

    tasks.update_task(1, "Learn Pytest", "Study testing")

    assert saved_data[0]["title"] == "Learn Pytest"
    assert saved_data[0]["description"] == "Study testing"



def test_delete_task(mock_tasks):
    saved_data, initial_tasks = mock_tasks

    tasks.delete_task(1)

    assert len(saved_data) == 1
    assert saved_data[0]["id"] == 2



def test_complete_task(mock_tasks):
    saved_data, initial_tasks = mock_tasks

    tasks.complete_task(1)

    assert saved_data[0]["completed"] is True