print(2 ** 100)            # int never overflows
print(0.1 + 0.2)           # binary floats are approximate
print(round(0.1 + 0.2, 2)) # round for display
z = 3 + 4j
print(z.real, z.imag, abs(z))
print(True + True, isinstance(True, int))
result = print("side effect")   # print returns None
print(result is None)
