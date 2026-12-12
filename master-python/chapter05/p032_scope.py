def make_counter():
    total = 0                    # enclosing
    def increment():
        nonlocal total           # rebind enclosing name
        total += 1
        return total
    return increment

tick = make_counter()
tick(); tick()
print(tick())                    # 3: total survives calls
