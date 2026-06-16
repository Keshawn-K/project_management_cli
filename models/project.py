from models.task import Task


class Project:
    def __init__(self, title, owner):
        self.title = title
        self.owner = owner
        self.tasks = []
        self.contributors = []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        return task

    def complete_task(self, title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                task.complete()
                return True
        return False

    def add_contributor(self, username):
        if username not in self.contributors:
            self.contributors.append(username)

    def to_dict(self):
        return {
            "title": self.title,
            "owner": self.owner,
            "tasks": [t.to_dict() for t in self.tasks],
            "contributors": self.contributors,
        }

    @classmethod
    def from_dict(cls, data):
        proj = cls(data["title"], data["owner"])
        proj.tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        proj.contributors = data.get("contributors", [])
        return proj

    def __repr__(self):
        return f"Project(title={self.title}, owner={self.owner}, tasks={len(self.tasks)})"