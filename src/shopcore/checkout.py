
from shopcore.discount import apply_discount
from shopcore.pricing import calculate_total
from shopcore.shipping import calculate_shipping_costs


def calculate_checkout_total(items, code):
    total = calculate_total(items)
    discount = apply_discount(total, code)
    shipping_costs = calculate_shipping_costs(discount)
    return discount + shipping_costs