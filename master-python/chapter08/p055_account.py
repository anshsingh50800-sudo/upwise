class Account:
    """A simple bank account."""

    def __init__(self, owner, balance=0):
        self.owner = owner          # attribute
        self.balance = balance

    def deposit(self, amount):      # method
        self.balance += amount
        return self.balance

acc1 = Account("Asha", 500)
acc2 = Account("Ravi")
acc1.deposit(250)
print(acc1.owner, acc1.balance, acc2.owner, acc2.balance)
