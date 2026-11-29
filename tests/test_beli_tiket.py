"""Latihan 3 · Alur pembelian tiket (20 menit).

Harga CAT 3 = Rp750.000, jadi 2 tiket = Rp1.500.000.
Kunci latihan ini: Total Bayar DIVERIFIKASI, bukan cuma diklik.
"""
import re

from playwright.sync_api import Page, expect

EMAIL = "budi@warticket.test"
KATA_SANDI = "Budi12345"
KONSER = "Harmoni Nusantara 2026"


def test_beli_dua_tiket_cat3(warticket: Page):
    # 1. login (masih copy-paste dari test_login; di sesi 2 jadi page object)
    warticket.get_by_role("link", name="Masuk").click()
    warticket.get_by_label("Email").fill(EMAIL)
    warticket.get_by_label("Kata sandi").fill(KATA_SANDI)
    warticket.get_by_role("button", name="Masuk").click()

    # 2. buka konser
    warticket.get_by_text(KONSER).first.click()
    expect(warticket.get_by_role("heading", name=KONSER)).to_be_visible()

    # 3. pilih kategori dan isi jumlah
    # kartu kategori tidak punya nama tombol yang jelas, jadi pakai test id
    warticket.get_by_test_id("kategori-cat3").click()
    warticket.get_by_label("Jumlah Tiket").fill("2")

    # 4. verifikasi total bayar
    # JANGAN pakai get_by_text("Rp1.500.000"): itu juga harga kartu CAT 2,
    # jadi bisa salah elemen. Ambil kotak totalnya langsung.
    expect(warticket.locator("#total")).to_have_text("Rp1.500.000")

    # 5. checkout, lalu ambil kode pesanan dari pesan sukses
    warticket.get_by_role("button", name="Checkout").click()
    pesan = warticket.get_by_text(re.compile(r"Pesanan WT-\d+ berhasil dibuat"))
    expect(pesan).to_be_visible()
    kode = re.search(r"WT-\d+", pesan.inner_text()).group()

    # 6. cek pesanan yang BARU dibuat (bukan pesanan lama dari run sebelumnya)
    warticket.get_by_role("link", name="Pesanan Saya").click()
    pesanan = warticket.get_by_test_id(f"pesanan-{kode}")
    expect(pesanan).to_contain_text("CAT 3 · 2 tiket")
    expect(pesanan).to_contain_text("Menunggu Pembayaran")

    # Selesai duluan: timer batas bayar tampil
    expect(pesanan.get_by_test_id("timer")).to_be_visible()
