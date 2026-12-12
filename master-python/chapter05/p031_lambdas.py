square = lambda x: x * x
products = [("pen", 10), ("bag", 650), ("ink", 45)]
print(square(7), sorted(products, key=lambda p: p[1]))
