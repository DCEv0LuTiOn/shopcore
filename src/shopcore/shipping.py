def calculate_shipping_costs(total_price: float) -> float:
    # Calculate shipping costs based on the total price of the order.

    if total_price <= 0:
        raise ValueError
    elif total_price == 0: 
        return 0 
    elif total_price >= 50:
        return 0
     

    return 4.90  # Placeholder for shipping cost calculation logic.