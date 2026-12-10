from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


def test_remove_product_from_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.remove_product("sauce-labs-backpack")

    assert cart_page.item_names == []
    assert cart_page.continue_shopping_button.is_displayed()
