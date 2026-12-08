import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LOGGER = logging.getLogger(__name__)


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def product_count(self):
        products = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )
        return len(products)

    def add_product(self, product_slug):
        LOGGER.info("Adding product %s to cart", product_slug)
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, f"add-to-cart-{product_slug}"))
        )
        button.click()

    def open_cart(self):
        LOGGER.info("Opening shopping cart")
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(self.driver, 10).until(EC.url_contains("/cart.html"))
