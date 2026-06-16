import json
import os
from models.user import User
from models.project import Project

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PROJECTS_FILE = os.path.join(DATA_DIR, "projects.json")


def _ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def load_users():
    _ensure_data_dir()
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, "r") as f:
            data = json.load(f)
        return {k: User.from_dict(v) for k, v in data.items()}
    except (json.JSONDecodeError, KeyError):
        return {}


def save_users(users):
    _ensure_data_dir()
    with open(USERS_FILE, "w") as f:
        json.dump({k: v.to_dict() for k, v in users.items()}, f, indent=2)


def load_projects():
    _ensure_data_dir()
    if not os.path.exists(PROJECTS_FILE):
        return {}
    try:
        with open(PROJECTS_FILE, "r") as f:
            data = json.load(f)
        return {k: Project.from_dict(v) for k, v in data.items()}
    except (json.JSONDecodeError, KeyError):
        return {}


def save_projects(projects):
    _ensure_data_dir()
    with open(PROJECTS_FILE, "w") as f:
        json.dump({k: v.to_dict() for k, v in projects.items()}, f, indent=2)