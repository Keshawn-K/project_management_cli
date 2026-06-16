import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich import box

import storage
from models.user import User
from models.project import Project

console = Console()


# ── Users ──────────────────────────────────────────────────────────────────────

def cmd_add_user(args):
    users = storage.load_users()
    name = args.name.strip()
    uid = name.lower().replace(" ", "_")
    if uid in users:
        console.print(f"[yellow]User '{name}' already exists.[/yellow]")
        return
    users[uid] = User(name)
    storage.save_users(users)
    console.print(f"[green]✓ User '{name}' added.[/green]")


def cmd_list_users(args):
    users = storage.load_users()
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return
    table = Table(title="Users", box=box.ROUNDED)
    table.add_column("Name", style="cyan")
    table.add_column("Projects", style="magenta")
    for u in users.values():
        table.add_row(u.name, str(len(u.project_titles)))
    console.print(table)


# ── Projects ───────────────────────────────────────────────────────────────────

def cmd_add_project(args):
    users = storage.load_users()
    projects = storage.load_projects()
    uid = args.user.strip().lower().replace(" ", "_")
    if uid not in users:
        console.print(f"[red]User '{args.user}' not found.[/red]")
        return
    title = args.title.strip()
    if title in projects:
        console.print(f"[yellow]Project '{title}' already exists.[/yellow]")
        return
    proj = Project(title, users[uid].name)
    projects[title] = proj
    users[uid].add_project(title)
    storage.save_projects(projects)
    storage.save_users(users)
    console.print(f"[green]✓ Project '{title}' added for {users[uid].name}.[/green]")


def cmd_list_projects(args):
    users = storage.load_users()
    projects = storage.load_projects()
    uid = args.user.strip().lower().replace(" ", "_")
    if uid not in users:
        console.print(f"[red]User '{args.user}' not found.[/red]")
        return
    user = users[uid]
    if not user.project_titles:
        console.print(f"[yellow]{user.name} has no projects.[/yellow]")
        return
    table = Table(title=f"{user.name}'s Projects", box=box.ROUNDED)
    table.add_column("Title", style="cyan")
    table.add_column("Tasks", style="magenta")
    table.add_column("Contributors", style="green")
    for title in user.project_titles:
        proj = projects.get(title)
        if proj:
            table.add_row(proj.title, str(len(proj.tasks)), ", ".join(proj.contributors) or "—")
    console.print(table)


# ── Tasks ──────────────────────────────────────────────────────────────────────

def cmd_add_task(args):
    projects = storage.load_projects()
    title = args.project.strip()
    if title not in projects:
        console.print(f"[red]Project '{title}' not found.[/red]")
        return
    projects[title].add_task(args.title.strip())
    storage.save_projects(projects)
    console.print(f"[green]✓ Task '{args.title}' added to '{title}'.[/green]")


def cmd_complete_task(args):
    projects = storage.load_projects()
    proj_title = args.project.strip()
    if proj_title not in projects:
        console.print(f"[red]Project '{proj_title}' not found.[/red]")
        return
    if projects[proj_title].complete_task(args.title.strip()):
        storage.save_projects(projects)
        console.print(f"[green]✓ Task '{args.title}' marked complete.[/green]")
    else:
        console.print(f"[red]Task '{args.title}' not found in '{proj_title}'.[/red]")


def cmd_list_tasks(args):
    projects = storage.load_projects()
    title = args.project.strip()
    if title not in projects:
        console.print(f"[red]Project '{title}' not found.[/red]")
        return
    proj = projects[title]
    if not proj.tasks:
        console.print(f"[yellow]No tasks in '{title}'.[/yellow]")
        return
    table = Table(title=f"Tasks: {title}", box=box.ROUNDED)
    table.add_column("Task", style="cyan")
    table.add_column("Status", style="magenta")
    for task in proj.tasks:
        status = "[green]Done[/green]" if task.completed else "[red]Pending[/red]"
        table.add_row(task.title, status)
    console.print(table)


# ── Contributors ───────────────────────────────────────────────────────────────

def cmd_add_contributor(args):
    users = storage.load_users()
    projects = storage.load_projects()
    proj_title = args.project.strip()
    uid = args.user.strip().lower().replace(" ", "_")
    if proj_title not in projects:
        console.print(f"[red]Project '{proj_title}' not found.[/red]")
        return
    if uid not in users:
        console.print(f"[red]User '{args.user}' not found.[/red]")
        return
    projects[proj_title].add_contributor(users[uid].name)
    storage.save_projects(projects)
    console.print(f"[green]✓ {users[uid].name} added as contributor to '{proj_title}'.[/green]")


# ── Parser ─────────────────────────────────────────────────────────────────────

def build_parser():
    parser = argparse.ArgumentParser(
        prog="project_cli",
        description="Project Management CLI Tool"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-user", help="Add a new user")
    p.add_argument("--name", required=True, help="User name")

    sub.add_parser("list-users", help="List all users")

    p = sub.add_parser("add-project", help="Add a project to a user")
    p.add_argument("--user", required=True, help="Owner username")
    p.add_argument("--title", required=True, help="Project title")

    p = sub.add_parser("list-projects", help="List projects for a user")
    p.add_argument("--user", required=True, help="Username")

    p = sub.add_parser("add-task", help="Add a task to a project")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--title", required=True, help="Task title")

    p = sub.add_parser("complete-task", help="Mark a task as complete")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--title", required=True, help="Task title")

    p = sub.add_parser("list-tasks", help="List tasks for a project")
    p.add_argument("--project", required=True, help="Project title")

    p = sub.add_parser("add-contributor", help="Add a contributor to a project")
    p.add_argument("--project", required=True, help="Project title")
    p.add_argument("--user", required=True, help="Username to add")

    return parser


COMMANDS = {
    "add-user": cmd_add_user,
    "list-users": cmd_list_users,
    "add-project": cmd_add_project,
    "list-projects": cmd_list_projects,
    "add-task": cmd_add_task,
    "complete-task": cmd_complete_task,
    "list-tasks": cmd_list_tasks,
    "add-contributor": cmd_add_contributor,
}


def main():
    parser = build_parser()
    args = parser.parse_args()
    fn = COMMANDS.get(args.command)
    if fn:
        fn(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()