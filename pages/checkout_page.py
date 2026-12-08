import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LOGGER = logging.getLogger(__name__)


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    def enter_customer_information(self, first_name, last_name, postal_code):
        LOGGER.info("Entering checkout customer information")
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)

    def continue_to_overview(self):
        self.driver.find_element(By.ID, "continue").click()
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-step-two.html"))

    def finish_order(self):
        LOGGER.info("Confirming checkout order")
        self.driver.find_element(By.ID, "finish").click()
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )

    @property
    def confirmation_message(self):
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text
