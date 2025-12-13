from models.user import User
from myapp.data.users import (
    authenticate_user,
    get_user_by_username,
    insert_user,
    hash_password
)

class AuthManager:
    """
    AuthManager handles all authentication-related logic.
    This separates business logic from the Streamlit UI.
    """

    @staticmethod
    def login(username: str, password: str):
        if authenticate_user(username, password):
            user_data = get_user_by_username(username)
            return User(
                username=user_data[1],
                password=user_data[2],
                role=user_data[3]
            )
        return None

    @staticmethod
    def register(username: str, password: str, role: str = "user"):
        hashed_pw = hash_password(password)
        return insert_user(username, hashed_pw, role)
