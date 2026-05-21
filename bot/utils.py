import re
from functools import wraps


def log_command(func):
    @wraps(func)
    def wrapper(message, *args, **kwargs):
        user_id = message['chat']['id']
        text = message.get('text', '')

        print(f"User {user_id} used command: {text}")

        return func(message, *args, **kwargs)

    return wrapper


facts = [
    "Bugatti Chiron has 1500 HP.",
    "Tesla cars use electric motors.",
    "BMW was founded in Germany.",
    "Toyota is one of the most reliable brands.",
    "Ferrari started in 1939."
]


def fact_generator():
    for fact in facts:
        yield fact


fact_gen = fact_generator()


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email) is not None