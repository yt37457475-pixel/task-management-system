
from models.task import Task
from models.task_types import TaskFactory
from storage.json_storage import JSONStorage

class TaskService:

    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def get_all_tasks(self) -> list[Task]:
        data = self.storage.load_tasks()

        tasks = []

        for item in data:
            task = Task.from_dict(item)
            tasks.append(task)

        return tasks

    def add_task(
        self,
        title: str,
        description: str,
        task_type: str = "normal"
    ) -> Task:

        tasks = self.get_all_tasks()

        new_id = max(
            (task.task_id for task in tasks),
            default=0
        ) + 1

        new_task = TaskFactory.create_task(
            task_type=task_type,
            task_id=new_id,
            title=title,
            description=description
        )

        tasks.append(new_task)

        data = [task.to_dict() for task in tasks]

        self.storage.save_tasks(data)

        return new_task

    def update_task(
        self,
        task_id: int,
        new_title: str,
        new_description: str
    ) -> Task:

        tasks = self.get_all_tasks()

        for task in tasks:
            if task.task_id == task_id:
                task.title = new_title
                task.description = new_description

                data = [task.to_dict() for task in tasks]
                self.storage.save_tasks(data)

                return task

        raise ValueError(f"Task with ID {task_id} not found.")

    def delete_task(self, task_id: int) -> None:
        tasks = self.get_all_tasks()

        for task in tasks:
            if task.task_id == task_id:
                tasks.remove(task)

                data = [task.to_dict() for task in tasks]
                self.storage.save_tasks(data)

                return

        raise ValueError(f"Task with ID {task_id} not found.")

    def complete_task(self, task_id: int) -> Task:
        tasks = self.get_all_tasks()

        for task in tasks:
            if task.task_id == task_id:
                task.completed = True

                data = [task.to_dict() for task in tasks]
                self.storage.save_tasks(data)

                return task

        raise ValueError(f"Task with ID {task_id} not found.")

    def search_task(self, keyword: str) -> list[Task]:
        tasks = self.get_all_tasks()

        results = []

        for task in tasks:
            if keyword.lower() in task.title.lower():
                results.append(task)

        return results

    def filter_tasks(self, completed: bool) -> list[Task]:
        tasks = self.get_all_tasks()

        results = []

        for task in tasks:
            if task.completed == completed:
                results.append(task)

        return results