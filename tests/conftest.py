import base64
import logging
import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras as html_extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage

LOGGER = logging.getLogger(__name__)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    if os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(lambda current: "/inventory.html" in current.current_url)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    test_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = SCREENSHOT_DIR / f"{timestamp}_{test_name}.png"

    try:
        if browser.save_screenshot(str(screenshot_path)):
            LOGGER.error("Saved failure screenshot: %s", screenshot_path)
            report_extras = getattr(report, "extras", [])
            image_content = base64.b64encode(screenshot_path.read_bytes()).decode("ascii")
            report_extras.append(
                html_extras.image(image_content, name="Failure screenshot")
            )
            report.extras = report_extras
        else:
            LOGGER.error("WebDriver did not save failure screenshot for %s", item.nodeid)
    except WebDriverException:
        LOGGER.exception("Could not capture failure screenshot for %s", item.nodeid)
