class Point:
    def __init__(self, x: float, y: float):
        self.x = x                  # stored on this object
        self.y = y

    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x) ** 2 +
                (self.y - other.y) ** 2) ** 0.5

a, b = Point(0, 0), Point(3, 4)
print(a.distance_to(b), Point.distance_to(b, a))
a.label = "origin"                  # attributes can be added
print(vars(a))                      # the object's own data
