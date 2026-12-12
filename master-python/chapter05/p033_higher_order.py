def apply_twice(func, value):
    return func(func(value))

names = ["ravi", "Asha", "meera"]
print(apply_twice(lambda x: x * 3, 2))
print(max(names, key=len), sorted(names, key=str.lower))
