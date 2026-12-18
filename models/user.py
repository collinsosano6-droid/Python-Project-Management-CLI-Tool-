# models/user.py
# A User owns many projects.
from models.project import Project


class User:
    def __init__(self, name, email="", projects=None):
        self.name = name
        self.email = email
        self.projects = projects if projects else []  # list of Project objects

    def add_project(self, project):
        """Add a Project object to this user."""
        self.projects.append(project)

    def find_project(self, title):
        """Return this user's project with the given title, or None."""
        for project in self.projects:
            if project.title.lower() == title.lower():
                return project
        return None

    def __str__(self):
        return f"{self.name} ({len(self.projects)} projects)"

    def to_dict(self):
        return {"name": self.name,
                "email": self.email,
                "projects": [p.to_dict() for p in self.projects]}

    @classmethod
    def from_dict(cls, data):
        projects = [Project.from_dict(p) for p in data["projects"]]
        return cls(data["name"], data["email"], projects)
