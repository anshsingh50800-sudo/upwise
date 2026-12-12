age, user = 17, None
print("adult" if age >= 18 else "minor")
print(user and user.upper())     # stops at None
print(user or "anonymous")       # first truthy value
