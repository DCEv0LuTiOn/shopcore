from dataclasses import dataclass


@dataclass
class CartItem:
    price: float
    quantity: int
    

    def _post_init__(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative.")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative.")