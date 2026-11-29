import pytest
from playwright.sync_api import Page

WARTICKET = "https://padepokanqa.com/warticket"
RUANG = "pkcy9t7eku49"  # ruang pribadimu (mode Bersih/Regresi diatur di Automation Testing)


@pytest.fixture
def warticket(page: Page) -> Page:
    """Membuka beranda WarTicket di ruang latihanmu."""
    page.goto(f"{WARTICKET}?ruang={RUANG}" if RUANG else WARTICKET)
    return page
