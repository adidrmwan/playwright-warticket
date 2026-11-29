"""Tugas sebelum sesi 2 · Checkout sampai lunas (Jurus 5).

Batas bayar pendek, jadi test ini langsung bayar tanpa jeda.
"""
import re

from playwright.sync_api import Page, expect

EMAIL = "budi@warticket.test"
KATA_SANDI = "Budi12345"
KONSER = "Harmoni Nusantara 2026"


def test_checkout_sampai_lunas(warticket: Page):
    warticket.get_by_role("link", name="Masuk").click()
    warticket.get_by_label("Email").fill(EMAIL)
    warticket.get_by_label("Kata sandi").fill(KATA_SANDI)
    warticket.get_by_role("button", name="Masuk").click()

    warticket.get_by_text(KONSER).first.click()
    warticket.get_by_test_id("kategori-cat3").click()
    warticket.get_by_label("Jumlah Tiket").fill("1")
    warticket.get_by_role("button", name="Checkout").click()

    pesan = warticket.get_by_text(re.compile(r"Pesanan WT-\d+ berhasil dibuat"))
    kode = re.search(r"WT-\d+", pesan.inner_text()).group()

    warticket.get_by_role("link", name="Pesanan Saya").click()
    pesanan = warticket.get_by_test_id(f"pesanan-{kode}")
    pesanan.get_by_role("button", name="Bayar").click()

    expect(pesanan).to_contain_text("Lunas")
    expect(pesanan.get_by_role("button", name="Bayar")).to_have_count(0)
