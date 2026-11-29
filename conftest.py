import pytest,os
from dotenv import load_dotenv
from playwright.sync_api import Page

load_dotenv()

WARTICKET = "https://padepokanqa.com/warticket"
RUANG = os.getenv("RUANG", "")


@pytest.fixture
def warticket(page: Page) -> Page:
    """Membuka beranda WarTicket di ruang latihanmu."""
    page.goto(f"{WARTICKET}?ruang={RUANG}" if RUANG else WARTICKET)
    return page
