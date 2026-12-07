def apply_discount(total, code):
    if code == "save10":
        return total * 0.9  # Apply a 10% discount
    elif code == "save20":
        return total * 0.8  # Apply a 20% discount
    

    return total  # No discount applied