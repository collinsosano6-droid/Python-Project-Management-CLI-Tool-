# models/task.py
# A Task is one small job inside a project.

class Task:
    def __init__(self, title, assigned_to="", status="pending"):
        self.title = title            # what needs doing
        self.assigned_to = assigned_to  # name of the user doing it (can be empty)
        self.status = status          # "pending" or "complete"

    @property
    def is_complete(self):
        """True if the task is finished (a property is used like a variable)."""
        return self.status == "complete"

    def complete(self):
        """Mark this task as finished."""
        self.status = "complete"

    def __str__(self):
        mark = "x" if self.is_complete else " "
        return f"[{mark}] {self.title}"

    def to_dict(self):
        """Turn the task into a dictionary so it can be saved as JSON."""
        return {"title": self.title,
                "assigned_to": self.assigned_to,
                "status": self.status}

    @classmethod
    def from_dict(cls, data):
        """Build a Task back from a dictionary loaded from JSON."""
        return cls(data["title"], data["assigned_to"], data["status"])
