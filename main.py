import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)



from task_manager.tasks import (
    add_task,
    view_task,
    update_task,
    delete_task,
    complete_task
)
def get_task_id():
    try:
        task_id = int(input("Enter task ID: "))
        return task_id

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
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
              title = input("Enter task title: ")
              description = input("Enter task description: ")
              try:
                add_task(title, description)

              except ValueError as error:
                 print(f"Error: {error}")
              
        elif choice == "2":
            view_task()

        elif choice == "3":
            task_id = get_task_id()
            new_title = input("Enter new title: ")
            new_description = input("Enter new description: ")
            update_task(task_id, new_title, new_description)

        elif choice == "4":
            task_id = get_task_id()
            delete_task(task_id)

        elif choice == "5":
            task_id = get_task_id()
            complete_task(task_id)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()




from task_manager.tasks import TaskFactory

task = TaskFactory.create_task("urgent", "Finish Project")

print(task.title)
print(task.priority)




task1 = TaskFactory.create_task("normal", "Learn Python")
task2 = TaskFactory.create_task("urgent", "Finish Project")
task3 = TaskFactory.create_task("scheduled", "Meeting")


print(task1.priority)
print(task2.priority)
print(task3.priority)



from task_manager.tasks import filter_tasks
completed_tasks = filter_tasks(True)
print(completed_tasks)