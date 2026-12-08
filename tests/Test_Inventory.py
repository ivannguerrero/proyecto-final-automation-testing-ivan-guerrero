from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


def test_inventory_displays_products(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)

    assert inventory_page.product_count == 6


def test_add_product_to_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.open_cart()

    assert "Sauce Labs Backpack" in CartPage(logged_in_driver).item_names
