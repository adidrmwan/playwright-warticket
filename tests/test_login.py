import re
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

PASSWORD = "Budi12345"
PASSWORD_INVALID = "12345"
EMAIL = "budi@warticket.test"

@pytest.mark.smoke
@pytest.mark.login
def test_invalid_password(warticket: Page) -> None:
    login = LoginPage(warticket)
    login.click_login_page()
    login.do_login(EMAIL, PASSWORD_INVALID)
    login.validate_invalid_password()

@pytest.mark.positive
@pytest.mark.login
def test_success_login(warticket: Page) -> None:
    login = LoginPage(warticket)
    login.click_login_page()
    login.do_login("budi@warticket.test", PASSWORD)
    login.validate_user_success_login()
