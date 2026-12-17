from dataclasses import dataclass, field

@dataclass
class Cart:
    name: str
    items: list = field(default_factory=list)


cart1 = Cart("Cart 1")
cart2 = Cart("Cart 2")

cart1.items.append("pen")

print(cart1.items)
print(cart2.items)