from flask import Flask, abort, jsonify, redirect, render_template, request, session, url_for

from config import Config
from controllers.admin import AdminController
from controllers.auth import AuthController
from controllers.user import UserController
from decorators import login_required
from services.bot_service import BotService
from services.db_service import DatabaseService


app = Flask(__name__)
app.config.from_object(Config)

db_service = DatabaseService()
bot_service = BotService()
auth_controller = AuthController(db_service, bot_service)
admin_controller = AdminController(db_service, bot_service)
user_controller = UserController(db_service)


@app.context_processor
def inject_current_user():
    user = None
    if session.get("user_id"):
        user = db_service.get_user_by_id(session["user_id"])
    return {"current_user": user}


@app.route("/")
def index():
    if session.get("role") == "admin":
        return redirect(url_for("admin_dashboard"))
    if session.get("user_id"):
        return redirect(url_for("user_dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        success, message = auth_controller.login(username, password)
        if success:
            if session.get("role") == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("user_dashboard"))
        return render_template("login.html", error=message)
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        telegram_id = request.form.get("telegram_id", "")
        success, message = auth_controller.register(username, password, telegram_id)
        if success:
            return redirect(url_for("login"))
        return render_template("register.html", error=message)
    return render_template("register.html")


@app.route("/logout", methods=["POST"])
@login_required()
def logout():
    auth_controller.logout()
    return redirect(url_for("login"))


@app.route("/admin/dashboard")
@login_required(role="admin")
def admin_dashboard():
    stats = admin_controller.dashboard_stats()
    return render_template("admin_dashboard.html", stats=stats)


@app.route("/admin/users")
@login_required(role="admin")
def admin_users():
    users = admin_controller.list_users()
    return render_template("admin_users.html", users=users)


@app.route("/admin/users/search")
@login_required(role="admin")
def admin_users_search():
    query = request.args.get("q", "")
    users = admin_controller.search_users(query)
    return jsonify([user.to_dict() for user in users])


@app.route("/admin/users/create", methods=["POST"])
@login_required(role="admin")
def admin_create_user():
    data = {
        "username": request.form.get("username", ""),
        "password": request.form.get("password", ""),
        "role": request.form.get("role", "user"),
        "telegram_id": request.form.get("telegram_id", ""),
    }
    success, message = admin_controller.create_user(data)
    if not success:
        users = admin_controller.list_users()
        return render_template("admin_users.html", users=users, error=message)
    return redirect(url_for("admin_users"))


@app.route("/admin/users/delete/<int:user_id>", methods=["POST"])
@login_required(role="admin")
def admin_delete_user(user_id):
    if user_id == session.get("user_id"):
        abort(403)
    admin_controller.delete_user(user_id)
    return redirect(url_for("admin_users"))


@app.route("/admin/data")
@login_required(role="admin")
def admin_data():
    page = request.args.get("page", 1, type=int)
    records, total_pages = admin_controller.list_all_records(page=page, per_page=10)
    return render_template("admin_data.html", records=records, page=page, total_pages=total_pages)


@app.route("/user/dashboard")
@login_required()
def user_dashboard():
    records = user_controller.get_my_records(session["user_id"])
    return render_template("user_dashboard.html", records=records)


@app.route("/user/profile", methods=["GET", "POST"])
@login_required()
def user_profile():
    if request.method == "POST":
        password = request.form.get("password", "")
        success, message = user_controller.update_profile(session["user_id"], {"password": password})
        profile = user_controller.get_profile(session["user_id"])
        return render_template("user_profile.html", profile=profile, message=message, success=success)
    profile = user_controller.get_profile(session["user_id"])
    return render_template("user_profile.html", profile=profile)


@app.route("/user/records/add", methods=["POST"])
@login_required()
def add_record():
    data = {
        "name": request.form.get("name", ""),
        "horse_power": request.form.get("horse_power", ""),
        "fuel_type": request.form.get("fuel_type", ""),
        "cost": request.form.get("cost", ""),
    }
    success, message = user_controller.add_record(session["user_id"], data)
    if not success:
        records = user_controller.get_my_records(session["user_id"])
        return render_template("user_dashboard.html", records=records, error=message)
    return redirect(url_for("user_dashboard"))


@app.route("/api/records")
@login_required()
def api_records():
    if session.get("role") == "admin":
        records = db_service.get_all_records()
    else:
        records = db_service.get_records_by_user(session["user_id"])
    return jsonify([record.to_dict() for record in records])


@app.errorhandler(403)
def forbidden(_error):
    return render_template("403.html"), 403


if __name__ == "__main__":
    app.run(debug=Config.DEBUG)

@app.route('/user/records/add', methods=['GET', 'POST'])
def add_record():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        brand = request.form.get('brand')
        model = request.form.get('model')
        horse_power = request.form.get('horse_power')
        cost = request.form.get('cost')

        records = db_service.load_records()

        new_record = {
            "id": len(records) + 1,
            "user_id": session['user_id'],
            "brand": brand,
            "model": model,
            "horse_power": horse_power,
            "cost": cost
        }

        records.append(new_record)

        db_service.save_records(records)

        return redirect('/user/dashboard')

    return render_template('add_record.html')
