def make_multiplier(factor):
    def multiply(x):
        return x * factor         # factor comes from outside
    return multiply               # return the function itself

triple = make_multiplier(3)
double = make_multiplier(2)
print(triple(10), double(10))
print(triple.__closure__[0].cell_contents)
