
import logging

from services.task_service import TaskService
from storage.json_storage import JSONStorage


logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


storage = JSONStorage()
task_service = TaskService(storage)


def get_task_id() -> int | None:
    try:
        return int(input("Enter task ID: "))

    except ValueError:
        print("Invalid ID! Please enter a number.")
        return None


def main():
    logging.info("Application started")

    while True:
        print("\n========== TASK MANAGER ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Complete Task")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")

            print("\nSelect Task Type:")
            print("1. Normal")
            print("2. Urgent")
            print("3. Scheduled")

            task_choice = input("Choose task type: ").strip()

            task_types = {
                "1": "normal",
                "2": "urgent",
                "3": "scheduled"
            }

            if task_choice not in task_types:
                print("Invalid task type.")
                continue

            try:
                task = task_service.add_task(
                    title,
                    description,
                    task_types[task_choice]
                )

                print(f"Task '{task.title}' added successfully.")
                print(f"Priority: {task.priority}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            tasks = task_service.get_all_tasks()

            if not tasks:
                print("No tasks found.")
            else:
                print("\n========== ALL TASKS ==========")

                for task in tasks:
                    status = "Completed" if task.completed else "Pending"

                    print(f"""
ID: {task.task_id}
Title: {task.title}
Description: {task.description}
Status: {status}
Priority: {task.priority}
-------------------------------
""")

        elif choice == "3":
            task_id = get_task_id()

            if task_id is None:
                continue

            new_title = input("Enter new title: ")
            new_description = input("Enter new description: ")

            try:
                task_service.update_task(
                    task_id,
                    new_title,
                    new_description
                )
                print("Task updated successfully.")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            task_id = get_task_id()

            if task_id is None:
                continue

            try:
                task_service.delete_task(task_id)
                print("Task deleted successfully.")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            task_id = get_task_id()

            if task_id is None:
                continue

            try:
                task_service.complete_task(task_id)
                print("Task completed successfully.")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "6":
            keyword = input("Enter search keyword: ")
            tasks = task_service.search_task(keyword)

            if not tasks:
                print("No matching tasks found.")
            else:
                for task in tasks:
                    print(
                        f"{task.task_id}: {task.title} "
                        f"| Priority: {task.priority}"
                    )

        elif choice == "7":
            status = input("Show completed tasks? (y/n): ").lower()

            if status not in ("y", "n"):
                print("Invalid choice.")
                continue

            tasks = task_service.filter_tasks(status == "y")

            if not tasks:
                print("No matching tasks found.")
            else:
                for task in tasks:
                    print(
                        f"{task.task_id}: {task.title} "
                        f"| Priority: {task.priority}"
                    )

        elif choice == "8":
            logging.info("Application closed")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
