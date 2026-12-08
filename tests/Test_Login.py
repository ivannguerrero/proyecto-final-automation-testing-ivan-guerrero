import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage

TEST_DATA = Path(__file__).parent / "data" / "login_cases.json"
with TEST_DATA.open(encoding="utf-8") as data_file:
    LOGIN_CASES = json.load(data_file)


@pytest.mark.parametrize("credentials", LOGIN_CASES, ids=lambda case: case["name"])
def test_login_scenarios(driver, credentials):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(credentials["username"], credentials["password"])

    if credentials["expected"] == "success":
        assert "/inventory.html" in driver.current_url
    else:
        assert login_page.error_message == credentials["expected_error"]
