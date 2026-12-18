
class Task:
    def __init__(
        self,
        task_id: int,
        title: str,
        description: str,
        completed: bool = False,
        priority: str = "Normal"
    ):
        if not title.strip():
            raise ValueError("Task title cannot be empty.")

        if not description.strip():
            raise ValueError("Task description cannot be empty.")

        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = priority

    def to_dict(self) -> dict:
        return {
            "id": self.task_id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data["description"],
            completed=data["completed"],
            priority=data.get("priority", "Normal")
        )
