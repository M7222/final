from models.record import Record


class UserController:
    def __init__(self, db_service):
        self.db_service = db_service

    def get_profile(self, user_id):
        user = self.db_service.get_user_by_id(user_id)
        records = self.db_service.get_records_by_user(user_id)
        return {"user": user, "record_count": len(records)}

    def update_profile(self, user_id, data):
        password = data.get("password", "")
        if len(password) < 6:
            return False, "Password must be at least 6 characters."
        user = self.db_service.get_user_by_id(user_id)
        user.set_password(password)
        self.db_service.update_user(user)
        return True, "Password updated."

    def get_my_records(self, user_id):
        return self.db_service.get_records_by_user(user_id)

    def add_record(self, user_id, data):
        try:
            name = data.get("name", "").strip()
            horse_power = int(data.get("horse_power", ""))
            fuel_type = data.get("fuel_type", "").strip()
            cost = int(data.get("cost", ""))
        except ValueError:
            return False, "Horse power and cost must be numbers."

        if not name or not fuel_type or horse_power <= 0 or cost <= 0:
            return False, "All fields are required and numbers must be positive."

        record = Record(self.db_service.next_record_id(), user_id, name, horse_power, fuel_type, cost)
        self.db_service.add_record(record)
        return True, "Record added."

