print(-7 // 2, -7 % 2, 2 ** 3 ** 2)
x = 5
print(1 < x < 10, not x > 3)
name = "" or "guest"            # or returns an operand
print(name)
READ, WRITE = 0b100, 0b010      # bit flags
perms = READ | WRITE
print(bin(perms), bool(perms & WRITE))
if (n := len("python")) > 5:    # walrus operator
    print("long word:", n)
a = [1, 2]; b = [1, 2]
print(a == b, a is b)           # equal, not identical
