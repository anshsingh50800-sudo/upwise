import gc, sys, weakref
a = [1, 2, 3]
b = a
c = [a]
print(sys.getrefcount(a))       # a, b, c[0] + the argument

class Node:
    other = None

x, y = Node(), Node()
x.other, y.other = y, x          # a cycle: counts never
del x, y                         # reach 0 after del...
print("freed:", gc.collect() >= 2)    # ...the GC frees them
class Cache: pass
obj = Cache()
ref = weakref.ref(obj)           # does not keep obj alive
del obj
print(ref())                     # None: object already freed
