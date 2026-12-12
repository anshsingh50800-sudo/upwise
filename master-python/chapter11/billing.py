
def add_gst(amount: float, rate: float = 0.18) -> float:
    if amount < 0:
        raise ValueError("amount must be >= 0")
    return round(amount * (1 + rate), 2)
