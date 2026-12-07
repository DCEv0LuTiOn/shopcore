from shopcore.models import CartItem 

def calculate_total(items: list[CartItem]) -> float:
    total = 0


    for item in items:
        total += item.price * item.quantity

    return total

