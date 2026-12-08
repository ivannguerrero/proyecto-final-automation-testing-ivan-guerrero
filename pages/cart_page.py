import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LOGGER = logging.getLogger(__name__)


class CartPage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def item_names(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "cart_contents_container"))
        )
        return [
            item.text
            for item in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        ]

    @property
    def continue_shopping_button(self):
        return self.driver.find_element(By.ID, "continue-shopping")

    def remove_product(self, product_slug):
        LOGGER.info("Removing product %s from cart", product_slug)
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, f"remove-{product_slug}"))
        )
        button.click()

    def start_checkout(self):
        LOGGER.info("Starting checkout")
        checkout_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        )
        checkout_button.click()
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-step-one.html"))
