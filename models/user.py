class User:
    def __init__(self, name, user_id=None):
        self.user_id = user_id or name.lower().replace(" ", "_")
        self.name = name
        self.project_titles = []

    def add_project(self, title):
        if title not in self.project_titles:
            self.project_titles.append(title)

    def to_dict(self):
        return {"user_id": self.user_id, "name": self.name, "project_titles": self.project_titles}

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["user_id"])
        user.project_titles = data.get("project_titles", [])
        return user

    def __repr__(self):
        return f"User(name={self.name}, projects={len(self.project_titles)})"