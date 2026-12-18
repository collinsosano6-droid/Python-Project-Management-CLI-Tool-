# models/project.py
# A Project belongs to one user and holds many tasks.
from models.task import Task


class Project:
    def __init__(self, title, description="", due_date="", tasks=None):
        self.title = title
        self.description = description
        self.due_date = due_date              # stored as text, e.g. "2026-12-31"
        self.tasks = tasks if tasks else []   # a list of Task objects

    def add_task(self, task):
        """Add a Task object to this project."""
        self.tasks.append(task)

    def find_task(self, title):
        """Return the task with this title, or None if it does not exist."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def __str__(self):
        done = sum(1 for t in self.tasks if t.is_complete)
        return f"{self.title} ({done}/{len(self.tasks)} tasks done)"

    def to_dict(self):
        return {"title": self.title,
                "description": self.description,
                "due_date": self.due_date,
                "tasks": [task.to_dict() for task in self.tasks]}

    @classmethod
    def from_dict(cls, data):
        tasks = [Task.from_dict(t) for t in data["tasks"]]
        return cls(data["title"], data["description"], data["due_date"], tasks)
