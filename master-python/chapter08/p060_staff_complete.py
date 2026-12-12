class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary
    def pay(self):
        return self.salary / 12
    def describe(self):
        return self.name

class Manager(Employee):                 # inherit
    def __init__(self, name, salary, team):
        super().__init__(name, salary)   # reuse parent
        self.team = team

    def describe(self):                  # override
        base = super().describe()        # ...and extend
        return f"{base} (team of {len(self.team)})"

m = Manager("Asha", 1_200_000, ["Ravi", "John"])
print(m.describe(), m.pay(), isinstance(m, Employee))
