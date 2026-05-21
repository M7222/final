from datetime import datetime


class Record:
    def __init__(self, record_id, user_id, name, horse_power, fuel_type, cost, created_at=None):
        self.id = int(record_id)
        self.user_id = int(user_id)
        self.name = name
        self.horse_power = int(horse_power)
        self.fuel_type = fuel_type
        self.cost = int(cost)
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "name": self.name,
            "horse_power": self.horse_power,
            "fuel_type": self.fuel_type,
            "cost": self.cost,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            record_id=data["id"],
            user_id=data["user_id"],
            name=data["name"],
            horse_power=data["horse_power"],
            fuel_type=data["fuel_type"],
            cost=data["cost"],
            created_at=data.get("created_at"),
        )

