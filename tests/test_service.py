import pytest

from services.task_service import TaskService


class FakeStorage:

    def __init__(self):
        self.data = []

    def load_tasks(self):
        return self.data.copy()

    def save_tasks(self, tasks):
        self.data = tasks.copy()


@pytest.fixture
def service():
    storage = FakeStorage()
    return TaskService(storage)


def test_add_task(service):
    task = service.add_task(
        "Learn Python",
        "Study OOP"
    )

    assert task.task_id == 1
    assert task.title == "Learn Python"
    assert len(service.get_all_tasks()) == 1


def test_update_task(service):
    task = service.add_task("Learn Python", "Study OOP")

    service.update_task(
        task.task_id,
        "Learn Pytest",
        "Study testing"
    )

    updated = service.get_all_tasks()[0]

    assert updated.title == "Learn Pytest"
    assert updated.description == "Study testing"


def test_delete_task(service):
    task = service.add_task("Learn Python", "Study OOP")

    service.delete_task(task.task_id)

    assert service.get_all_tasks() == []


def test_complete_task(service):
    task = service.add_task("Learn Python", "Study OOP")

    service.complete_task(task.task_id)

    assert service.get_all_tasks()[0].completed is True


def test_search_task(service):
    service.add_task("Learn Python", "Study OOP")
    service.add_task("Learn Java", "Study Java")

    results = service.search_task("python")

    assert len(results) == 1
    assert results[0].title == "Learn Python"


def test_filter_tasks(service):
    service.add_task("Learn Python", "Study OOP")
    task = service.add_task("Learn Java", "Study Java")

    service.complete_task(task.task_id)

    completed = service.filter_tasks(True)
    pending = service.filter_tasks(False)

    assert len(completed) == 1
    assert len(pending) == 1