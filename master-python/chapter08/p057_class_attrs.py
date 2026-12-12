class Employee:
    company = "Apex Tech"            # class attribute
    count = 0

    def __init__(self, name, salary):
        self.name, self.salary = name, salary
        Employee.count += 1          # update the shared one

    def raise_pay(self, pct):        # instance method
        self.salary = round(self.salary * (1 + pct / 100))

e1, e2 = Employee("Asha", 50000), Employee("Ravi", 42000)
e1.raise_pay(10)
print(e1.salary, e2.salary, Employee.count, e2.company)
e2.company = "Freelance"             # creates an instance attr
print(e1.company, e2.company, Employee.company)
