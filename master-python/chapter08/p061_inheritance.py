import json

class JSONMixin:                         # adds one ability
    def to_json(self):
        return json.dumps(vars(self))

class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels
    def describe(self):
        return f"{self.wheels} wheels"

class Car(Vehicle):                      # level 2
    def __init__(self, brand):
        super().__init__(4)
        self.brand = brand
    def describe(self):                  # override
        return f"{self.brand} car, " + super().describe()

class ElectricCar(JSONMixin, Car):       # level 3 + mixin
    def describe(self):
        return super().describe() + ", battery"

ev = ElectricCar("Tata")
print(ev.describe())
print(ev.to_json())
