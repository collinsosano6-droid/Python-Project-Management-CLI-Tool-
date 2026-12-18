# main.py - the command-line entry point
import argparse
from datetime import datetime
from rich.table import Table      # external package (installed with pip)
from rich.console import Console

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_users, save_users, DATA_FILE

console = Console()


def find_user(users, name):
    """Look up a user by name. Stop with a clear message if not found."""
    for user in users:
        if user.name.lower() == name.lower():
            return user
    raise ValueError(f"No user called '{name}'. Use add-user first.")


def find_project(users, title):
    """Look up a project by title across all users. Returns (user, project)."""
    for user in users:
        project = user.find_project(title)
        if project:
            return user, project
    raise ValueError(f"No project called '{title}'.")


# ---- one function per command; each returns True if data was changed ----

def add_user(args, users):
    if any(u.name.lower() == args.name.lower() for u in users):
        raise ValueError(f"User '{args.name}' already exists.")
    users.append(User(args.name, args.email))
    print(f"Added user {args.name}")
    return True


def list_users(args, users):
    table = Table(title="Users")
    table.add_column("Name")
    table.add_column("Email")
    table.add_column("Projects")
    for u in users:
        table.add_row(u.name, u.email or "-", str(len(u.projects)))
    console.print(table)
    return False


def add_project(args, users):
    user = find_user(users, args.user)
    if args.due:
        # This line raises ValueError if the date format is wrong
        datetime.strptime(args.due, "%Y-%m-%d")
    user.add_project(Project(args.title, args.description, args.due))
    print(f"Added project '{args.title}' to {user.name}")
    return True


def list_projects(args, users):
    table = Table(title="Projects")
    table.add_column("Owner")
    table.add_column("Project")
    table.add_column("Due")
    for user in users:
        if args.user and user.name.lower() != args.user.lower():
            continue          # skip other users when --user is given
        for p in user.projects:
            table.add_row(user.name, str(p), p.due_date or "-")
    console.print(table)
    return False

def search_projects(args, users):
    word = args.query.lower()
    table = Table(title=f"Projects matching '{args.query}'")
    table.add_column("Owner")
    table.add_column("Project")
    for user in users:
        for p in user.projects:
            if word in p.title.lower() or word in p.description.lower():
                table.add_row(user.name, str(p))
    console.print(table)
    return False

def add_task(args, users):
    user, project = find_project(users, args.project)
    if args.assign:
        find_user(users, args.assign)   # make sure the assignee exists
    project.add_task(Task(args.title, args.assign))
    print(f"Added task '{args.title}' to {project.title}")
    return True


def list_tasks(args, users):
    user, project = find_project(users, args.project)
    for task in project.tasks:
        who = f" -> {task.assigned_to}" if task.assigned_to else ""
        print(f"{task}{who}")
    return False


def complete_task(args, users):
    user, project = find_project(users, args.project)
    task = project.find_task(args.task)
    if task is None:
        raise ValueError(f"No task called '{args.task}'.")
    task.complete()
    print(f"Completed '{task.title}'")
    return True

def build_parser():
    """Describe every command the program understands."""
    parser = argparse.ArgumentParser(description="Project tracker CLI")
    parser.add_argument("--data-file", default=DATA_FILE, help="JSON file to use")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-user", help="create a user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", default="")
    p.set_defaults(func=add_user)

    p = sub.add_parser("list-users", help="show all users")
    p.set_defaults(func=list_users)

    p = sub.add_parser("add-project", help="add a project to a user")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--due", default="", help="YYYY-MM-DD")
    p.set_defaults(func=add_project)

    p = sub.add_parser("list-projects", help="show projects")
    p.add_argument("--user", help="only this user's projects")
    p.set_defaults(func=list_projects)

    p = sub.add_parser("search-projects", help="search by keyword")
    p.add_argument("--query", required=True)
    p.set_defaults(func=search_projects)

    p = sub.add_parser("add-task", help="add a task to a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--assign", default="", help="user to assign")
    p.set_defaults(func=add_task)

    p = sub.add_parser("list-tasks", help="show a project's tasks")
    p.add_argument("--project", required=True)
    p.set_defaults(func=list_tasks)

    p = sub.add_parser("complete-task", help="mark a task complete")
    p.add_argument("--project", required=True)
    p.add_argument("--task", required=True)
    p.set_defaults(func=complete_task)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    users = load_users(args.data_file)
    try:
        changed = args.func(args, users)
        if changed:
            save_users(users, args.data_file)
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    main()
