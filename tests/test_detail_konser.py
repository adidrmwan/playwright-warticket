"""Latihan 1 · Membuka detail konser (10 menit)."""
from playwright.sync_api import Page, expect


def test_buka_detail_konser(warticket: Page):
    konser = "Harmoni Nusantara 2026"

    # .first karena nama konser bisa muncul lebih dari sekali di beranda
    warticket.get_by_text(konser).first.click()

    judul = warticket.get_by_role("heading", name=konser)
    expect(judul).to_be_visible()
