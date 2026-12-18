# Project Tracker CLI

A command-line tool to manage users, their projects, and project tasks.
Data is saved in `data/data.json`.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Commands
```bash
python main.py add-user --name "Alex" --email alex@example.com
python main.py list-users
python main.py add-project --user "Alex" --title "CLI Tool" --due 2026-12-31
python main.py list-projects --user "Alex"
python main.py search-projects --query "cli"
python main.py add-task --project "CLI Tool" --title "Add parser" --assign "Alex"
python main.py list-tasks --project "CLI Tool"
python main.py complete-task --project "CLI Tool" --task "Add parser"
```
Use `python main.py --help` to see all commands.

## Features
- Users own projects, projects own tasks
- Saves and loads JSON; handles missing or damaged files
- Pretty tables with `rich`

## Tests
```bash
pytest
```

## Known issues
- Project titles should be unique across all users
- No edit or delete commands yet
