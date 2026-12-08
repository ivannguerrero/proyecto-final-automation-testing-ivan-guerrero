from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def test_remove_product_from_cart(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.remove_product("sauce-labs-backpack")

    assert cart_page.item_names == []
    assert cart_page.continue_shopping_button.is_displayed()


def test_complete_checkout(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.open_cart()

    CartPage(logged_in_driver).start_checkout()
    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.enter_customer_information("Ada", "Lovelace", "12345")
    checkout_page.continue_to_overview()
    checkout_page.finish_order()

    assert checkout_page.confirmation_message == "Thank you for your order!"
