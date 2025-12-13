class User:
    def __init__(self, username: str, password: str, role: str = "user"):
        self.username = username
        self.password = password
        self.role = role

    def is_admin(self) -> bool:
        return self.role == "admin"

    def to_tuple(self):
        return (self.username, self.password, self.role)

    def __str__(self):
        return f"User(username={self.username}, role={self.role})"
