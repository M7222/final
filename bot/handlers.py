import json
import os
import requests

from bot.models import Car
from bot.utils import log_command, validate_email, fact_gen
import config
from config import DATA_FILE

DATA_FOLDER = 'user_data'


if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)



def get_user_file(chat_id):
    return os.path.join(DATA_FOLDER, f'cars_{chat_id}.json')



def load_data(chat_id):
    file_path = get_user_file(chat_id)

    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            json.dump([], f)

    with open(file_path, 'r') as f:
        return json.load(f)

def save_data(chat_id, data):
    file_path = get_user_file(chat_id)

    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)



def send_message(chat_id, text):
    url = f'https://api.telegram.org/bot{config.BOT_TOKEN}/sendMessage'

    payload = {
        'chat_id': chat_id,
        'text': text
    }

    requests.post(url, json=payload)


@log_command
def start_command(message):
    chat_id = message['chat']['id']

    text = (
        'Welcome to Car Bot! \n\n'
        'Use /help to see all commands.'
    )

    send_message(chat_id, text)

@log_command
def help_command(message):
    chat_id = message['chat']['id']

    text = (
        '/start - start bot\n'
        '/help - show commands\n'
        '/echo text - repeat text\n'
        '/save name,hp,fuel,cost - save car\n'
        '/list - list all cars\n'
        '/fact - random fact\n'
        '/validate email - validate email\n'
        '/about - about bot\n'
        '/custom text - chinese translation'
    )

    send_message(chat_id, text)

@log_command
def echo_command(message):
    chat_id = message['chat']['id']

    text = message['text'].replace('/echo', '').strip()

    if text:
        send_message(chat_id, text)
    else:
        send_message(chat_id, 'Write text after /echo')

@log_command
def save_command(message):
    chat_id = message['chat']['id']

    try:
        text = message['text'].replace('/save', '').strip()

        name, hp, fuel, cost = text.split(',')

        car = Car(name, int(hp), fuel, int(cost))

        cars = load_data(chat_id)

        cars.append({
            'name': car.name,
            'horse_power': car.horse_power,
            'fuel_type': car.fuel_type,
            'cost': car.cost
        })

        save_data(chat_id, cars)
        send_message(chat_id, 'Car saved successfully!')

    except:
        send_message(chat_id, 'Use format: /save name,hp,fuel,cost')

@log_command
def list_command(message):
    chat_id = message['chat']['id']

    cars = load_data(chat_id)
    if not cars:
        send_message(chat_id, 'No cars saved.')
        return

    text = 'Saved Cars:\n\n'

    for car in cars:
        text += (
            f"Name: {car['name']}\n"
            f"HP: {car['horse_power']}\n"
            f"Fuel: {car['fuel_type']}\n"
            f"Cost: ${car['cost']}\n\n"
        )

    send_message(chat_id, text)

@log_command
def fact_command(message):
    chat_id = message['chat']['id']

    global fact_gen

    try:
        fact = next(fact_gen)
    except StopIteration:
        from bot.utils import fact_generator

        fact_gen = fact_generator()
        fact = next(fact_gen)

    send_message(chat_id, fact)

@log_command
def validate_command(message):
    chat_id = message['chat']['id']

    text = message['text'].replace('/validate', '').strip()

    if validate_email(text):
        send_message(chat_id, 'Valid email ')
    else:
        send_message(chat_id, 'Invalid email ')


@log_command
def about_command(message):
    chat_id = message['chat']['id']

    car = "message: Records API + Telegram Bot status: running students: Miras Askar and etc."

    send_message(chat_id, str(car))

@log_command
def custom_command(message):
    chat_id = message['chat']['id']

    text = message['text'].replace('/custom', '').strip()

    dictionary = {
        'hello': '你好',
        'car': '汽车',
        'bmw': '宝马',
        'toyota': '丰田'
    }

    translated = dictionary.get(text.lower(), 'Translation not found')

    send_message(chat_id, translated)

def handle_update(update):
    if 'message' not in update:
        return

    message = update['message']

    text = message.get('text', '')

    if text.startswith('/start'):
        start_command(message)

    elif text.startswith('/help'):
        help_command(message)

    elif text.startswith('/echo'):
        echo_command(message)

    elif text.startswith('/save'):
        save_command(message)

    elif text.startswith('/list'):
        list_command(message)

    elif text.startswith('/fact'):
        fact_command(message)

    elif text.startswith('/validate'):
        validate_command(message)

    elif text.startswith('/about'):
        about_command(message)

    elif text.startswith('/custom'):
        custom_command(message)