import math

from models.user import User


class AdminController:
    def __init__(self, db_service, bot_service):
        self.db_service = db_service
        self.bot_service = bot_service

    def dashboard_stats(self):
        users = self.db_service.get_all_users()
        records = self.db_service.get_all_records()
        recent_users = sorted(users, key=lambda user: user.created_at, reverse=True)[:5]
        return {
            "total_users": len(users),
            "total_records": len(records),
            "recent_users": recent_users,
        }

    def list_users(self):
        return self.db_service.get_all_users()

    def search_users(self, query):
        query = query.lower().strip()
        users = self.db_service.get_all_users()
        if not query:
            return users
        return [user for user in users if query in user.username.lower() or query in user.role.lower()]

    def create_user(self, data):
        username = data.get("username", "").strip()
        password = data.get("password", "")
        role = data.get("role", "user")
        telegram_id = data.get("telegram_id", "").strip()

        if len(username) < 3 or len(password) < 6:
            return False, "Username must be at least 3 characters and password at least 6."
        if role not in ["admin", "user"]:
            return False, "Invalid role."
        if self.db_service.get_user_by_username(username):
            return False, "Username already exists."

        user = User(
            self.db_service.next_user_id(),
            username,
            User.hash_password(password),
            role,
            telegram_id=telegram_id,
        )
        self.db_service.add_user(user)
        self.bot_service.notify_admin_action("create_user", f"username={username}, role={role}")
        return True, "User created."

    def delete_user(self, user_id):
        self.db_service.delete_user(user_id)
        self.bot_service.notify_admin_action("delete_user", f"user_id={user_id}")

    def list_all_records(self, page=1, per_page=10):
        records = self.db_service.get_all_records()
        total_pages = max(math.ceil(len(records) / per_page), 1)
        page = max(min(page, total_pages), 1)
        start = (page - 1) * per_page
        end = start + per_page
        return records[start:end], total_pages

