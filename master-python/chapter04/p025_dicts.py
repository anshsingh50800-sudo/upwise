stock = {"pen": 40, "book": 12}
stock["bag"] = 5                 # add
stock["pen"] -= 3                # update
print(stock.get("ink", 0))       # default instead of KeyError
stock.setdefault("ink", 0)
for item, qty in stock.items():
    print(f"{item:<5} {qty:>3}")
print(stock | {"gum": 9})        # merge (3.9+)
