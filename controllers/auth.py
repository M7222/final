from flask import session

from models.user import User


class AuthController:
    def __init__(self, db_service, bot_service):
        self.db_service = db_service
        self.bot_service = bot_service

    def login(self, username, password):
        user = self.db_service.get_user_by_username(username.strip())
        if not user or not user.check_password(password):
            return False, "Invalid username or password."
        session["user_id"] = user.id
        session["username"] = user.username
        session["role"] = user.role
        return True, "Logged in successfully."

    def logout(self):
        session.clear()

    def register(self, username, password, telegram_id=""):
        username = username.strip()
        if len(username) < 3 or len(password) < 6:
            return False, "Username must be at least 3 characters and password at least 6."
        if self.db_service.get_user_by_username(username):
            return False, "Username already exists."

        user = User(
            self.db_service.next_user_id(),
            username,
            User.hash_password(password),
            "user",
            telegram_id=telegram_id.strip(),
        )
        self.db_service.add_user(user)
        self.bot_service.notify_new_user(username)
        return True, "Registration successful."

