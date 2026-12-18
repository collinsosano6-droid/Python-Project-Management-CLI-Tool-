# tests/test_models.py - tests for the classes
from models.user import User
from models.project import Project
from models.task import Task


def test_task_starts_pending_then_completes():
    task = Task("Write code")
    assert task.status == "pending"
    task.complete()
    assert task.is_complete


def test_user_has_projects_and_projects_have_tasks():
    user = User("Alex")
    project = Project("CLI Tool")
    project.add_task(Task("Add parser"))
    user.add_project(project)
    assert user.projects[0].tasks[0].title == "Add parser"


def test_find_project_ignores_capitals():
    user = User("Alex")
    user.add_project(Project("CLI Tool"))
    assert user.find_project("cli tool") is not None
    assert user.find_project("missing") is None


def test_dict_round_trip():
    user = User("Alex", "a@x.com")
    project = Project("CLI", "desc", "2026-12-31")
    project.add_task(Task("t", "Alex"))
    user.add_project(project)
    copy = User.from_dict(user.to_dict())
    assert copy.to_dict() == user.to_dict()
