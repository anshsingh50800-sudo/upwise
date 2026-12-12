def apply_discount(price, percent):
    assert 0 <= percent <= 100, f"bad percent {percent}"
    return price * (1 - percent / 100)

print(apply_discount(200, 10))
try:
    apply_discount(200, 150)         # a bug in the caller
except AssertionError as e:
    print("AssertionError:", e)
