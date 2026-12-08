import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LOGGER = logging.getLogger(__name__)


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        LOGGER.info("Opening SauceDemo login page")
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        LOGGER.info("Submitting login for user %s", username)
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    @property
    def error_message(self):
        error = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        return error.text