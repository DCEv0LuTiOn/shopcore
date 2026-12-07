from shopcore.discount import apply_discount
from shopcore.pricing import calculate_total
from shopcore.models import CartItem
import pytest


# def test_calculate_total():
#     items = [
#         {"price": 10, "quantity": 2}
#        # {"price": 5, "quantity": 3},
#     ]

#     result = calculate_total(items)

#     assert result #== 35

# def test_empty_cart():
#     with pytest.raises(ValueError): 
#         calculate_total([]) 
    

# def test_dataclass():
#     item = [ 
#         CartItem(price=10, quantity=2),
#         CartItem(price=5, quantity=3)
#     ]

#     assert calculate_total(item) == 35


# @pytest.mark.parametrize(
#     "price, quantity, expected",
#     [
#         (10, 2, 20),
#         (5, 3, 15),
#         (0, 10, 0),
#         (2.5, 4, 10),
#     ],
# )
# def test_item_subtotal(price, quantity, expected):
#     assert calculate_total([CartItem(price=price, quantity=quantity)]) == expected




# @pytest.mark.parametrize(
#     "carts, expected",
#     [
#         ([CartItem(price=10, quantity=2), CartItem(price=5, quantity=3)], 35),
#         ([CartItem(price=5, quantity=3)], 15),
#     ],
# )
# def test_valid_carts(carts, expected):
#     assert calculate_total(carts) == expected



@pytest.mark.parametrize(
    "carts, expected, discount_code, umrechnung_discount",
    [
        ([CartItem(price=10, quantity=2), CartItem(price=5, quantity=3)], 35, "save10", 0.9),
        ([CartItem(price=5, quantity=3)], 15, "save20", 0.8),
    ],
)
def test_discount(carts, expected, discount_code, umrechnung_discount):
    assert pytest.approx(apply_discount(calculate_total(carts), discount_code)) == pytest.approx(expected * umrechnung_discount)   # Assuming a 10% discount for the code "save10"



def calculate_shipping_costs():
    assert calculate_shipping_costs(50) == 0 

