class Vehicle:
    def __init__(self, name, horse_power):
        self.name = name
        self.horse_power = horse_power

    def __str__(self):
        return f"Vehicle: {self.name} | HP: {self.horse_power}"


class Car(Vehicle):
    def __init__(self, name, horse_power, fuel_type, cost):
        super().__init__(name, horse_power)

        self.__cost = cost
        self.fuel_type = fuel_type

    @property
    def cost(self):
        return self.__cost

    @cost.setter
    def cost(self, value):
        if value > 0:
            self.__cost = value

    def full_info(self):
        return (
            f"Car: {self.name}\n"
            f"Horse Power: {self.horse_power}\n"
            f"Fuel Type: {self.fuel_type}\n"
            f"Cost: ${self.cost}"
        )

    def __str__(self):
        return self.full_info()