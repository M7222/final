# Final Exam Admin Panel

Flask admin panel with authentication, authorization, JSON storage, user records, and Telegram notifications.

## Features

- Session-based login, logout, and registration
- Two roles: `admin` and `user`
- Admin dashboard with users, records, pagination, and user deletion
- User dashboard with personal records and password update
- OOP structure with models, services, and controllers
- Telegram notifications through `BotService`
- Plain HTML, CSS, and JavaScript frontend

## How to Run

```bash
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Seeded Accounts

```text
Admin:
username = admin
password = admin123

User:
username = testuser
password = user123
```

## Telegram Setup

Set environment variables before running the app:

```bash
set BOT_TOKEN=your_bot_token
set CHAT_ID=your_admin_chat_id
python app.py
```

If `BOT_TOKEN` or `CHAT_ID` is missing or wrong, the Flask app will continue working and the error will be logged.

## Project Structure

```text
app.py
config.py
decorators.py
controllers/
models/
services/
templates/
static/
users.json
records.json
```

