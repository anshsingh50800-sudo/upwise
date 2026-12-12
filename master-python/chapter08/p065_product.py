from dataclasses import dataclass

@dataclass
class Product:
    sku: str
    name: str
    qty: int
    price: float

    def __post_init__(self):              # validation
        if self.qty < 0 or self.price < 0:
            raise ValueError("qty and price must be >= 0")

    @property
    def value(self) -> float:
        return self.qty * self.price

p = Product("P1", "Keyboard", 5, 1499.0)
print(p, p.value)
