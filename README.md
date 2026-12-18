# Project Tracker CLI

A command-line tool for managing a small team's work. You can create users, give each user
projects, add tasks to projects, assign tasks to people, and mark them complete. Everything is
saved to a local JSON file, so your data is still there the next time you run the program.

## Table of Contents
- [Features](#features)
- [How the Data is Organised](#how-the-data-is-organised)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Setup](#setup)
- [Usage](#usage)
- [Example Session](#example-session)
- [Running the Tests](#running-the-tests)
- [Error Handling](#error-handling)
- [Known Issues](#known-issues)
- [Future Improvements](#future-improvements)
- [Author](#author)

## Features
- Create and list users (name and email)
- Add projects to a user, with an optional description and due date
- List all projects, or only one user's projects
- Search projects by keyword (matches title and description)
- Add tasks to a project and optionally assign them to a user
- List a project's tasks and mark them complete
- Data saved as JSON, so nothing is lost between runs
- Friendly error messages for unknown users, projects, tasks and bad dates
- Pretty tables in the terminal using the `rich` package
- Automated tests using `pytest`

## How the Data is Organised
The program uses three classes with one-to-many relationships:

```
User  --has many-->  Project  --has many-->  Task
```

| Class   | Attributes                                   |
|---------|----------------------------------------------|
| User    | name, email, projects                        |
| Project | title, description, due_date, tasks          |
| Task    | title, assigned_to, status (pending/complete)|

## Project Structure
```
project-tracker/
├── main.py              # CLI entry point: commands and argument parsing
├── models/
│   ├── __init__.py
│   ├── user.py          # User class
│   ├── project.py       # Project class
│   └── task.py          # Task class
├── utils/
│   ├── __init__.py
│   └── storage.py       # load_users() and save_users() for JSON
├── data/
│   └── data.json        # saved data
├── tests/
│   ├── test_models.py   # tests for the classes
│   ├── test_storage.py  # tests for saving and loading
│   └── test_cli.py      # tests for the commands
├── conftest.py          # lets pytest find the project folders
├── requirements.txt     # packages the project needs
└── README.md
```

## Requirements
- Python 3.10 or newer
- Packages listed in `requirements.txt`:
  - `rich` for formatted tables
  - `pytest` for testing

## Setup
1. Clone the repository and move into the folder:
   ```bash
   git clone https://github.com/YOUR-USERNAME/project-tracker.git
   cd project-tracker
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```
3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run every command with `python main.py <command> [options]`.
To see all commands, run `python main.py --help`. To see the options for one command,
run for example `python main.py add-project --help`.

| Command           | What it does                      | Options                                                        |
|-------------------|-----------------------------------|----------------------------------------------------------------|
| `add-user`        | Create a user                     | `--name` (required), `--email`                                 |
| `list-users`      | Show all users                    | none                                                           |
| `add-project`     | Add a project to a user           | `--user`, `--title` (required), `--description`, `--due`       |
| `list-projects`   | Show projects                     | `--user` (only that user's projects)                           |
| `search-projects` | Search by keyword                 | `--query` (required)                                           |
| `add-task`        | Add a task to a project           | `--project`, `--title` (required), `--assign`                  |
| `list-tasks`      | Show a project's tasks            | `--project` (required)                                         |
| `complete-task`   | Mark a task complete              | `--project`, `--task` (both required)                          |

Dates use the format `YYYY-MM-DD`, for example `2026-12-31`.
Use `--data-file PATH` before the command to save to a different JSON file.

## Example Session
```bash
python main.py add-user --name "Alex" --email alex@example.com
python main.py add-user --name "Sam"
python main.py add-project --user "Alex" --title "CLI Tool" --description "Project tracker" --due 2026-12-31
python main.py add-task --project "CLI Tool" --title "Add parser" --assign "Alex"
python main.py add-task --project "CLI Tool" --title "Write README" --assign "Sam"
python main.py complete-task --project "CLI Tool" --task "Add parser"
python main.py list-projects
python main.py list-tasks --project "CLI Tool"
python main.py search-projects --query "tracker"
```
Expected output of `list-tasks`:
```
[x] Add parser -> Alex
[ ] Write README -> Sam
```

## Running the Tests
With the virtual environment active, run this from the project folder:
```bash
pytest
```
The tests cover the classes (`test_models.py`), JSON saving and loading (`test_storage.py`),
and the full command workflow including errors (`test_cli.py`). The tests use temporary files,
so they never change your real `data/data.json`.

## Error Handling
The program prints a clear message instead of crashing when:
- a user, project or task name cannot be found
- you try to add a user that already exists
- a due date is not in `YYYY-MM-DD` format
- the data file is missing (the program starts with no data) or damaged (it warns you and starts with no data)

Example:
```
$ python main.py add-project --user Ghost --title "X"
Error: No user called 'Ghost'. Use add-user first.
```

## Known Issues
- Project titles should be unique across all users, because task commands look a project up by title
- A damaged data file is replaced with empty data the next time something is saved
- There are no edit or delete commands yet

## Future Improvements
- Edit and delete commands for users, projects and tasks
- A `Person` parent class for `User` to inherit from
- Automatic ID numbers for each user, project and task
- Logging to help with debugging

## Author
**Collins Osano**
