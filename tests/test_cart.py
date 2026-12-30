import pytest
from shopping_cart.cart import ShoppingCart


def test_add_item():
    cart = ShoppingCart()

    cart.add("Laptop", 50000)

    assert cart.subtotal() == 50000


def test_subtotal_with_multiple_quantities():
    cart = ShoppingCart()

    cart.add("Laptop", 50000, 1)
    cart.add("Mouse", 500, 2)

    assert cart.subtotal() == 51000
    
    
def test_add_item_with_invalid_quantity():
    cart = ShoppingCart()

    with pytest.raises(ValueError):
        cart.add("Laptop", 50000, 0)


def test_coupon_can_only_be_applied_once():
    cart = ShoppingCart()
    cart.add("Laptop", 1000)

    cart.apply_coupon("SAVE10")

    with pytest.raises(ValueError):
        cart.apply_coupon("SAVE10")
        
        
def test_save10_applies_10_percent_discount():
    cart = ShoppingCart()
    cart.add("Laptop", 1000)

    cart.apply_coupon("SAVE10")

    assert cart.discounted_subtotal() == 900
    

def test_free_shipping_at_500():
    cart = ShoppingCart()
    cart.add("Product", 500)

    assert cart.shipping() == 0
    
    
def test_total_with_discount_and_shipping():
    cart = ShoppingCart()
    cart.add("Product", 400)

    cart.apply_coupon("SAVE10")

    assert cart.total() == 400
    

def test_invalid_coupon():
    cart = ShoppingCart()

    with pytest.raises(ValueError):
        cart.apply_coupon("INVALID")


def test_shipping_boundary_after_discount():
    cart = ShoppingCart()
    cart.add("Product", 555.56)
    cart.apply_coupon("SAVE10")

    assert cart.discounted_subtotal() >= 500
    assert cart.shipping() == 0