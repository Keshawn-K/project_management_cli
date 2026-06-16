import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models.user import User
from models.project import Project
from models.task import Task
import storage


# ── User tests ─────────────────────────────────────────────────────────────────

def test_user_creation():
    u = User("Alice")
    assert u.name == "Alice"
    assert u.user_id == "alice"

def test_user_add_project():
    u = User("Alice")
    u.add_project("My Project")
    assert "My Project" in u.project_titles

def test_user_no_duplicate_project():
    u = User("Alice")
    u.add_project("My Project")
    u.add_project("My Project")
    assert len(u.project_titles) == 1

def test_user_to_dict():
    u = User("Alice")
    u.add_project("X")
    d = u.to_dict()
    assert d["name"] == "Alice"
    assert "X" in d["project_titles"]

def test_user_from_dict():
    data = {"user_id": "alice", "name": "Alice", "project_titles": ["X"]}
    u = User.from_dict(data)
    assert u.name == "Alice"
    assert "X" in u.project_titles


# ── Task tests ─────────────────────────────────────────────────────────────────

def test_task_creation():
    t = Task("Write tests")
    assert t.title == "Write tests"
    assert t.completed is False

def test_task_complete():
    t = Task("Write tests")
    t.complete()
    assert t.completed is True

def test_task_to_dict():
    t = Task("Write tests")
    d = t.to_dict()
    assert d["title"] == "Write tests"
    assert d["completed"] is False

def test_task_from_dict():
    t = Task.from_dict({"title": "Do stuff", "completed": True})
    assert t.title == "Do stuff"
    assert t.completed is True


# ── Project tests ──────────────────────────────────────────────────────────────

def test_project_creation():
    p = Project("CLI Tool", "Alice")
    assert p.title == "CLI Tool"
    assert p.owner == "Alice"

def test_project_add_task():
    p = Project("CLI Tool", "Alice")
    p.add_task("Setup argparse")
    assert len(p.tasks) == 1
    assert p.tasks[0].title == "Setup argparse"

def test_project_complete_task():
    p = Project("CLI Tool", "Alice")
    p.add_task("Setup argparse")
    result = p.complete_task("Setup argparse")
    assert result is True
    assert p.tasks[0].completed is True

def test_project_complete_task_not_found():
    p = Project("CLI Tool", "Alice")
    result = p.complete_task("Nonexistent")
    assert result is False

def test_project_add_contributor():
    p = Project("CLI Tool", "Alice")
    p.add_contributor("Bob")
    assert "Bob" in p.contributors

def test_project_no_duplicate_contributor():
    p = Project("CLI Tool", "Alice")
    p.add_contributor("Bob")
    p.add_contributor("Bob")
    assert len(p.contributors) == 1

def test_project_to_dict():
    p = Project("CLI Tool", "Alice")
    p.add_task("Task 1")
    d = p.to_dict()
    assert d["title"] == "CLI Tool"
    assert len(d["tasks"]) == 1

def test_project_from_dict():
    data = {
        "title": "CLI Tool",
        "owner": "Alice",
        "tasks": [{"title": "Task 1", "completed": False}],
        "contributors": ["Bob"],
    }
    p = Project.from_dict(data)
    assert p.title == "CLI Tool"
    assert len(p.tasks) == 1
    assert "Bob" in p.contributors


# ── Storage tests ──────────────────────────────────────────────────────────────

def test_save_and_load_users(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "USERS_FILE", str(tmp_path / "users.json"))
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_path))
    users = {"alice": User("Alice")}
    storage.save_users(users)
    loaded = storage.load_users()
    assert "alice" in loaded
    assert loaded["alice"].name == "Alice"

def test_save_and_load_projects(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "PROJECTS_FILE", str(tmp_path / "projects.json"))
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_path))
    projects = {"CLI Tool": Project("CLI Tool", "Alice")}
    storage.save_projects(projects)
    loaded = storage.load_projects()
    assert "CLI Tool" in loaded
    assert loaded["CLI Tool"].owner == "Alice"