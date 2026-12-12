class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id, self.name = emp_id, name
        self.salary = salary

class Inventory:
    def __init__(self):
        self._items = {}               # sku -> [name, qty]
    def add(self, sku, name, qty):
        item = self._items.setdefault(sku, [name, 0])
        item[1] += qty
    def remove(self, sku, qty):
        if self._items.get(sku, [None, 0])[1] < qty:
            raise ValueError(f"not enough stock for {sku}")
        self._items[sku][1] -= qty
    def low_stock(self, limit=5):
        items = self._items.values()
        return [n for n, q in items if q < limit]

class Company:                       # composition
    def __init__(self, name):
        self.name, self.staff = name, []
        self.stock = Inventory()
    def hire(self, person):
        self.staff.append(person)
    def payroll(self):                       # per month
        return sum(p.salary for p in self.staff) / 12

c = Company("Apex Tech")
ravi = Employee("E2", "Ravi", 600_000)
c.hire(ravi); c.hire(Employee("E1", "Asha", 1_200_000))
c.stock.add("K1", "Keyboard", 8)
c.stock.add("M1", "Mouse", 3); c.stock.remove("K1", 5)
print([e.name for e in c.staff], round(c.payroll()))
print("Low stock:", c.stock.low_stock())
