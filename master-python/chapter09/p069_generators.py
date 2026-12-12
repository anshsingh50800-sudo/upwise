def fibonacci(limit):
    a, b = 0, 1
    while a < limit:
        yield a                   # pause here, give out a
        a, b = b, a + b           # resume here next time

gen = fibonacci(30)
print(type(gen).__name__, next(gen), next(gen))
print(list(gen))                  # the rest

def read_records(lines):
    for line in lines:
        if line.strip() and not line.startswith("#"):
            yield line.strip().split(",")

data = ["# header", "pen,10", "", "ink,4"]
print(list(read_records(data)))
