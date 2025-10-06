import os
from user import User

class UserRepository:
    def __init__(self, file_path="data/users.txt"):
        self.file_path = file_path
        # Creeaza fisierul daca nu exista
        if not os.path.exists(file_path):
            open(file_path, 'w').close()

    def save_user(self, user: User):
        with open(self.file_path, 'a') as file:
            file.write(str(user) + '\n')

    def get_all_users(self):
        users = []
        with open(self.file_path, 'r') as file:
            for line in file:
                user = User.from_string(line)
                if user:
                    users.append(user)
        return users

    def find_user(self, username, password):
        users = self.get_all_users()
        for user in users:
            if user.username == username and user.password == password:
                return user
        return None
