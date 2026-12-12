python = {"Asha", "Ravi", "Meera", "Ravi"}   # duplicate dropped
sql = {"Ravi", "John"}
print(sorted(python))            # sorted: sets have no order
print(sorted(python | sql), sorted(python & sql))
print(sorted(python - sql), sorted(python ^ sql))
print("Asha" in python)
