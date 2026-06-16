# Project Management CLI Tool

A Python command-line tool for managing users, projects, and tasks.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Run all commands from the `project_management_cli/` directory.

### Users

```bash
python cli.py add-user --name "Alice"
python cli.py list-users
```

### Projects

```bash
python cli.py add-project --user "Alice" --title "CLI Tool"
python cli.py list-projects --user "Alice"
```

### Tasks

```bash
python cli.py add-task --project "CLI Tool" --title "Implement add-task"
python cli.py complete-task --project "CLI Tool" --title "Implement add-task"
python cli.py list-tasks --project "CLI Tool"
```

### Contributors

```bash
python cli.py add-contributor --project "CLI Tool" --user "Bob"
```

## Project Structure
project_cli/

├── cli.py              # CLI entry point (argparse)

├── storage.py          # File I/O (JSON persistence)

├── models/

│   ├── user.py         # User class

│   ├── project.py      # Project class

│   └── task.py         # Task class

├── data/               # JSON data files (auto-created)

├── tests/

│   └── test_models.py  # pytest tests (19 tests)

└── requirements.txt

## Running Tests

```bash
python -m pytest tests/ -v
```