from dataclasses import dataclass, field

@dataclass(order=True, frozen=True)
class Item:
    price: float
    name: str = field(compare=False)
    tags: tuple = ()

a, b = Item(45.0, "ink"), Item(12.0, "pen", ("office",))
print(a, sorted([a, b])[0].name)
