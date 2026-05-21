import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-secret-key")
    DB_PATH = os.path.dirname(os.path.abspath(__file__))
    USERS_FILE = os.path.join(DB_PATH, "users.json")
    RECORDS_FILE = os.path.join(DB_PATH, "records.json")
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "8861739108:AAGzoLJIrDjBhtuEzctYGZIb_zQYt1KKdiQ")
    CHAT_ID = os.environ.get("CHAT_ID", "6824671930")
    DEBUG = True


# Backward-compatible names for the previous Assignment 4 bot files.
BOT_TOKEN = Config.BOT_TOKEN
CHAT_ID = Config.CHAT_ID
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "ym7222.pythonanywhere.com")
WEBHOOK_PATH = "/webhook"
DATA_FILE = os.path.join(Config.DB_PATH, "records.json")
