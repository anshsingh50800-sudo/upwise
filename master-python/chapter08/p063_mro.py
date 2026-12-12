class A:     greet = lambda self: "A"
class B(A):  greet = lambda self: "B"
class C(A):  greet = lambda self: "C"
class D(B, C): pass                    # the "diamond"

print(D().greet(), [k.__name__ for k in D.__mro__])
