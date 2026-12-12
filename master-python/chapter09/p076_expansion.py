def describe(name, age, city):
    return f"{name}, {age}, {city}"

row = ["Asha", 34, "Pune"]
info = {"name": "Ravi", "age": 29, "city": "Delhi"}
print(describe(*row))              # list  -> positional
print(describe(**info))            # dict  -> keyword
