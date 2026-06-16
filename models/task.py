class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def complete(self):
        self.completed = True

    def to_dict(self):
        return {"title": self.title, "completed": self.completed}

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data.get("completed", False))

    def __repr__(self):
        status = "✓" if self.completed else "✗"
        return f"Task({status} {self.title})"