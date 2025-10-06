from userRepository import UserRepository
from user import User

class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def login(self, username, password):
        user = self.repository.find_user(username, password)
        return user is not None

    def register(self, username, password):
        # Verifica daca userul exista deja
        all_users = self.repository.get_all_users()
        for user in all_users:
            if user.username == username:
                return False  # Username deja folosit

        # Salveaza user nou
        new_user = User(username, password)
        self.repository.save_user(new_user)
        return True
