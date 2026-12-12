class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius          # goes through setter

    @property
    def celsius(self):                  # read like an attr
        return self._celsius

    @celsius.setter
    def celsius(self, value):           # validate on write
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):               # computed, read-only
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
t.celsius = 30
print(t.celsius, t.fahrenheit)
try:
    t.celsius = -300
except ValueError as e:
    print("Rejected:", e)
