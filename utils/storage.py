# utils/storage.py
# Saves and loads our users from a JSON file.
import json
from models.user import User

DATA_FILE = "data/data.json"


def load_users(filename=DATA_FILE):
    """Read the JSON file and return a list of User objects."""
    try:
        with open(filename, "r") as file:
            data = json.load(file)
        return [User.from_dict(u) for u in data]
    except FileNotFoundError:
        return []            # first run: no file yet, so start empty
    except (json.JSONDecodeError, KeyError):
        print("Warning: data file is damaged, starting with no data.")
        return []
