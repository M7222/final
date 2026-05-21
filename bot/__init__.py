import telebot
from config import BOT_TOKEN

# 1. Инициализируем экземпляр бота (T1)
# Мы создаем его здесь один раз, чтобы использовать и в handlers.py, и в app.py
bot = telebot.TeleBot(BOT_TOKEN)

# 2. Импортируем хендлеры (обработчики команд)
# ВАЖНО: Импорт должен быть в самом конце файла после создания объекта 'bot'.
# Это нужно, чтобы избежать "циклической зависимости" (Circular Import),
# так как handlers.py, в свою очередь, будет импортировать 'bot' отсюда.
from . import handlers