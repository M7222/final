import hashlib
from datetime import datetime


class User:
    def __init__(self, user_id, username, password_hash, role="user", created_at=None, telegram_id=""):
        self.id = int(user_id)
        self.username = username
        self.password_hash = password_hash
        self.role = role
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.telegram_id = telegram_id

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def check_password(self, password):
        return self.password_hash == self.hash_password(password)

    def set_password(self, password):
        self.password_hash = self.hash_password(password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "password_hash": self.password_hash,
            "role": self.role,
            "created_at": self.created_at,
            "telegram_id": self.telegram_id,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            user_id=data["id"],
            username=data["username"],
            password_hash=data["password_hash"],
            role=data.get("role", "user"),
            created_at=data.get("created_at"),
            telegram_id=data.get("telegram_id", ""),
        )

