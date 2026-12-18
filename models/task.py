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
