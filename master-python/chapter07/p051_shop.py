def parse_price(text):
    return float(text)

def total(items):
    return sum(parse_price(p) for p in items)

def checkout(cart):
    return total(cart.values())

print(checkout({"pen": "10", "bag": "six"}))
