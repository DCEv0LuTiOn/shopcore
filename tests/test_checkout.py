import pytest
from shopcore.models import CartItem
from shopcore.checkout import calculate_checkout_total


@pytest.fixture
def sample_cart():
    return [
        CartItem(price=20, quantity=2),
        CartItem(price=5, quantity=3),
    ]



def test_checkout_with_discount(sample_cart):
    assert calculate_checkout_total(sample_cart, "SAVE10") == pytest.approx(55)

def test_checkout_with_discount(sample_cart):

    assert calculate_checkout_total(sample_cart.remove(0), "SAVE10") == pytest.approx(55)
