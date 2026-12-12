def compose(f, g):                # returns a new function
    return lambda x: f(g(x))

shout = compose(str.upper, str.strip)
ops = {"+": lambda a, b: a + b, "*": lambda a, b: a * b}
print(shout("  hello "), ops["*"](6, 7))
