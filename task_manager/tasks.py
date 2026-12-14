import logging

from .storage import load_tasks, save_tasks

def add_task(title: str, description: str) -> None:

    if not title.strip():
        raise ValueError("Task title cannot be empty.")

    if not description.strip():
        raise ValueError("Task description cannot be empty.")

    tasks = load_tasks()

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "title": title.strip(),
        "description": description.strip(),
        "completed": False
    }

    tasks.append(task)

    save_tasks(tasks)

    logging.info(f"Task '{title}' added successfully")

def view_task()->None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print ("\n========== YOUR TASKS ==========")

    for task in tasks:
        status = "Completed" if task["completed"] else "Not Completed"
        print(f"ID: {task['id']}, Title: {task['title']}, Description: {task['description']}, Status: {status}")


def update_task(task_id: int, new_title: str, new_description: str) -> None:
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            task["description"] = new_description
            save_tasks(tasks)
            logging.info(f"Task {task_id} updated successfully")
            return
    logging.warning(f"Task {task_id} not found")

def delete_task(task_id: int) -> None:
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)

            save_tasks(tasks)

            logging.info(f"Task {task_id} deleted successfully")
            return

    logging.warning(f"Task {task_id} not found")



def complete_task(task_id: int) -> None:
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True

            save_tasks(tasks)

            logging.info(f"Task {task_id} completed successfully")
            return

    logging.warning(f"Task {task_id} not found")





"""day 10"""
class NormalTask:
        def __init__(self, title):
                self.title = title
                self.priority = "Normal"


class UrgentTask:
    def __init__(self, title):
        self.title = title
        self.priority = "High"


class ScheduledTask:
    def __init__(self, title):
        self.title = title
        self.priority = "Scheduled"




class TaskFactory:

    @staticmethod
    def create_task(task_type, title):

        if task_type == "normal":
            return NormalTask(title)

        elif task_type == "urgent":
            return UrgentTask(title)

        elif task_type == "scheduled":
            return ScheduledTask(title)

        else:
            raise ValueError("Unknown task type")




def search_task(keyword: str):
    tasks = load_tasks()

    results = []

    for task in tasks:
        if keyword.lower() in task["title"].lower():
            results.append(task)

    return results




def filter_tasks(completed: bool):
    tasks = load_tasks()

    results = []

    for task in tasks:
        if task["completed"] == completed:
            results.append(task)

    return results