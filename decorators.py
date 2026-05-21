from functools import wraps

from flask import abort, redirect, session, url_for


def login_required(role=None):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            if not session.get("user_id"):
                return redirect(url_for("login"))
            if role and session.get("role") != role:
                abort(403)
            return function(*args, **kwargs)

        return wrapper

    return decorator

