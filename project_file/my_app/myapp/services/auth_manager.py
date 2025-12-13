from myapp.data.users import authenticate_user, insert_user, get_user_by_username
from models.user import User

class AuthManager:
    @staticmethod
    def login(username, password):
        if authenticate_user(username, password):
            user_data = get_user_by_username(username)
            return User(user_data[1], user_data[2], user_data[3])
        return None

    @staticmethod
    def register(username, password, role):
        return insert_user(username, password, role)
