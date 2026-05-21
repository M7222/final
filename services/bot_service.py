import asyncio
import logging

from config import Config


class BotService:
    def __init__(self, token=None, chat_id=None):
        self.token = token if token is not None else Config.BOT_TOKEN
        self.chat_id = chat_id if chat_id is not None else Config.CHAT_ID

    def send_message(self, text):
        if not self.token or not self.chat_id:
            logging.info("Telegram notification skipped: BOT_TOKEN or CHAT_ID is empty.")
            return False
        try:
            from telegram import Bot

            result = Bot(self.token).send_message(chat_id=self.chat_id, text=text)
            if asyncio.iscoroutine(result):
                asyncio.run(result)
            return True
        except Exception as error:
            logging.error("Telegram notification failed: %s", error)
            return False

    def notify_new_user(self, username):
        return self.send_message(f"New user registered: {username}")

    def notify_admin_action(self, action, detail):
        return self.send_message(f"Admin action: {action}. Detail: {detail}")

