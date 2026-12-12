class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __repr__(self):                  # for developers
        return f"Vector({self.x}, {self.y})"
    def __str__(self):                   # for users
        return f"({self.x}, {self.y})"
    def __add__(self, other):            # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)
    def __mul__(self, k):                # v * 3
        return Vector(self.x * k, self.y * k)
    def __eq__(self, other):             # v1 == v2
        return (self.x, self.y) == (other.x, other.y)
    def __abs__(self):                   # abs(v)
        return (self.x ** 2 + self.y ** 2) ** 0.5

v = Vector(3, 4) + Vector(1, 1) * 2
print(v, repr(v), abs(Vector(3, 4)), v == Vector(5, 6))
