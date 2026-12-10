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
        first_name_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "first-name"))
        )
        first_name_input.send_keys(first_name)
        last_name_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "last-name"))
        )
        last_name_input.send_keys(last_name)
        postal_code_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "postal-code"))
        )
        postal_code_input.send_keys(postal_code)

    def continue_to_overview(self):
        continue_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )
        continue_button.click()
        WebDriverWait(self.driver, 10).until(EC.url_contains("/checkout-step-two.html"))
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "summary_info"))
        )

    def finish_order(self):
        LOGGER.info("Confirming checkout order")
        finish_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "finish"))
        )
        finish_button.click()
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )

    @property
    def confirmation_message(self):
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text
