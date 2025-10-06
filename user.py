class User:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password

    def __str__(self):
        return f"{self.username},{self.password}"

    @staticmethod
    def from_string(data: str):
        parts = data.strip().split(",")
        if len(parts) == 2:
            return User(parts[0], parts[1])
        return None
