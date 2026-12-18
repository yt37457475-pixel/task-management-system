from models.task import Task


class NormalTask(Task):
    def __init__(self, task_id, title, description):
        super().__init__(task_id, title, description)
        self.priority = "Normal"


class UrgentTask(Task):
    def __init__(self, task_id, title, description):
        super().__init__(task_id, title, description)
        self.priority = "High"


class ScheduledTask(Task):
    def __init__(self, task_id, title, description):
        super().__init__(task_id, title, description)
        self.priority = "Scheduled"


class TaskFactory:

    @staticmethod
    def create_task(task_type, task_id, title, description):

        if task_type == "normal":
            return NormalTask(task_id, title, description)

        elif task_type == "urgent":
            return UrgentTask(task_id, title, description)

        elif task_type == "scheduled":
            return ScheduledTask(task_id, title, description)

        else:
            raise ValueError("Unknown task type.")