import pytest


@pytest.mark.regression
@pytest.mark.parametrize(
    "products",
    [
        ["Sauce Labs Backpack"],
        ["Sauce Labs Bike Light", "Sauce Labs Backpack"],
    ],
    ids=["one-product", "multiple-products"],
)
def test_user_can_add_and_remove_products(logged_in_inventory, products):
    for product in products:
        logged_in_inventory.add_product(product)

    assert logged_in_inventory.wait_for_cart_count(len(products)) == len(products)
    cart = logged_in_inventory.open_cart()
    assert cart.product_names() == products

    cart.remove_product(products[0])
    assert products[0] not in cart.product_names()
