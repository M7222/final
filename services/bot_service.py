import requests
from config import Config


class BotService:
    def __init__(self, token=None, chat_id=None):
        self.token = token if token else Config.BOT_TOKEN
        self.chat_id = chat_id if chat_id else Config.CHAT_ID

    def send_message(self, text):
        try:
            url = f"https://api.telegram.org/bot{self.token}/sendMessage"

            payload = {
                "chat_id": self.chat_id,
                "text": text
            }

            response = requests.post(url, json=payload)

            print("TELEGRAM RESPONSE:", response.status_code)
            print(response.text)

            return response.status_code == 200

        except Exception as e:
            print("Telegram Error:", e)
            return False

    def notify_new_user(self, username):
        return self.send_message(
            f"New user registered: {username}"
        )

    def notify_admin_action(self, action, detail):
        return self.send_message(
            f"Admin action: {action}\nDetail: {detail}"
        )