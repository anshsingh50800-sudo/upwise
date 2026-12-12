class BankError(Exception):
    """Base class for this application's errors."""

class InsufficientFunds(BankError):
    def __init__(self, balance, amount):
        super().__init__(f"need {amount}, have {balance}")
        self.shortfall = amount - balance

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount

for amt in (300, 900, -5):
    try:
        print("left:", withdraw(500, amt))
    except InsufficientFunds as e:
        print("Declined:", e, "| short by", e.shortfall)
    except ValueError as e:
        print("Invalid:", e)
