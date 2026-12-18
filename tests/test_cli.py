# tests/test_cli.py - tests that run real commands
from main import main
from utils.storage import load_users


def test_full_workflow(tmp_path):
    f = str(tmp_path / "data.json")
    assert main(["--data-file", f, "add-user", "--name", "Alex"]) == 0
    assert main(["--data-file", f, "add-project", "--user", "Alex", "--title", "CLI"]) == 0
    assert main(["--data-file", f, "add-task", "--project", "CLI", "--title", "Parser"]) == 0
    assert main(["--data-file", f, "complete-task", "--project", "CLI", "--task", "Parser"]) == 0
    assert load_users(f)[0].projects[0].tasks[0].is_complete


def test_unknown_user_returns_error(tmp_path):
    f = str(tmp_path / "data.json")
    assert main(["--data-file", f, "add-project", "--user", "Ghost", "--title", "X"]) == 1


def test_bad_date_returns_error(tmp_path):
    f = str(tmp_path / "data.json")
    main(["--data-file", f, "add-user", "--name", "Alex"])
    assert main(["--data-file", f, "add-project", "--user", "Alex",
                 "--title", "X", "--due", "tomorrow"]) == 1
