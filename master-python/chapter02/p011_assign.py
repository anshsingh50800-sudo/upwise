score = 90                 # bind a name to an int
best = score               # a second name, same object
x, y = 3, 4                # assign two names at once
a = b = 0                  # chained: both refer to 0
x, y = y, x                # swap without a temp variable
print(score, best, x, y, a, b)
