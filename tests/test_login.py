import re
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.login
def test_invalid_password(warticket: Page) -> None:

    # pre requisites
    #buka beranda + validate button login muncul
    expect(warticket.get_by_test_id("btnHeaderLogin")).to_be_visible()
    
    #step dimulai
    warticket.get_by_test_id("btnHeaderLogin").click()
    #validasi halaman login terbuka
    expect(warticket.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()
    expect(warticket.get_by_role("heading", name="Masuk ke WarTicket")).to_be_visible()
    expect(warticket.get_by_test_id("inputLoginPassword")).to_be_visible()
    expect(warticket.get_by_test_id("btnLoginSubmit")).to_be_visible()
    # step 1 input email
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    # step 2 input password
    warticket.get_by_test_id("inputLoginPassword").fill("12345")
    # step 3 click login button
    warticket.get_by_test_id("btnLoginSubmit").click()

    # expectation
    # validate error message
    expect(warticket.get_by_test_id("txtLoginError")).to_be_visible(timeout=30000)
