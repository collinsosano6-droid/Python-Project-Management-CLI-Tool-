# tests/test_storage.py - tests for saving and loading
from models.user import User
from utils.storage import load_users, save_users


def test_missing_file_gives_empty_list(tmp_path):      # tmp_path = a temp folder
    assert load_users(str(tmp_path / "nothing.json")) == []


def test_save_then_load(tmp_path):
    file = str(tmp_path / "data.json")
    save_users([User("Alex", "a@x.com")], file)
    assert load_users(file)[0].name == "Alex"


def test_damaged_file_gives_empty_list(tmp_path):
    file = tmp_path / "data.json"
    file.write_text("this is not json")
    assert load_users(str(file)) == []
