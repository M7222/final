import json
import os

from config import Config
from models.record import Record
from models.user import User


class DatabaseService:
    def __init__(self, users_file=None, records_file=None):
        self.users_file = users_file or Config.USERS_FILE
        self.records_file = records_file or Config.RECORDS_FILE
        self.ensure_files()

    def ensure_files(self):
        if not os.path.exists(self.users_file):
            self.save_users([
                User(1, "admin", User.hash_password("admin123"), "admin"),
                User(2, "testuser", User.hash_password("user123"), "user"),
            ])
        if not os.path.exists(self.records_file):
            self.save_records([
                Record(1, 2, "Toyota Camry", 203, "petrol", 27000),
                Record(2, 2, "Tesla Model 3", 283, "electric", 39000),
            ])

    def read_json(self, path):
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def write_json(self, path, data):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def get_all_users(self):
        return [User.from_dict(item) for item in self.read_json(self.users_file)]

    def save_users(self, users):
        self.write_json(self.users_file, [user.to_dict() for user in users])

    def get_user_by_id(self, user_id):
        return next((user for user in self.get_all_users() if user.id == int(user_id)), None)

    def get_user_by_username(self, username):
        return next((user for user in self.get_all_users() if user.username == username), None)

    def add_user(self, user):
        users = self.get_all_users()
        users.append(user)
        self.save_users(users)

    def update_user(self, updated_user):
        users = [updated_user if user.id == updated_user.id else user for user in self.get_all_users()]
        self.save_users(users)

    def delete_user(self, user_id):
        users = [user for user in self.get_all_users() if user.id != int(user_id)]
        self.save_users(users)
        records = [record for record in self.get_all_records() if record.user_id != int(user_id)]
        self.save_records(records)

    def next_user_id(self):
        users = self.get_all_users()
        return max([user.id for user in users], default=0) + 1

    def get_all_records(self):
        return [Record.from_dict(item) for item in self.read_json(self.records_file)]

    def save_records(self, records):
        self.write_json(self.records_file, [record.to_dict() for record in records])

    def get_records_by_user(self, user_id):
        return [record for record in self.get_all_records() if record.user_id == int(user_id)]

    def add_record(self, record):
        records = self.get_all_records()
        records.append(record)
        self.save_records(records)

    def next_record_id(self):
        records = self.get_all_records()
        return max([record.id for record in records], default=0) + 1

