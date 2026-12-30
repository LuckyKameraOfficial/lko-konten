"""Jalankan: python3 .claude/skills/fb-pro/test_cek.py"""
import unittest

from cek import cek


def status(teks, nama, **kw):
    return next(s for s, n, _ in cek(teks, **kw) if n == nama)


class TesCek(unittest.TestCase):
    def test_pancingan_tertangkap(self):
        for t in ["Like dan share ke teman kamu ya", "tag 3 temanmu", 'komen "MAU" di bawah', "Komen LINK nanti aku kirim",
                  "ketik amin", "Bagikan ke teman kalian", "share video ini", "Jangan lupa like", "LIKE, SHARE", "mention sahabatmu"]:
            with self.subTest(t):
                self.assertEqual(status(t, "PANCINGAN"), "GAGAL")

    def test_pilihan(self):
        for t in ["Komen A atau B", "ketik 1 kalau setuju"]:
            self.assertEqual(status(t, "PANCINGAN"), "GAGAL")
        for t in ["Lunasi utang dulu atau dana darurat dulu? Kenapa?", "Yang komen 3 orang"]:
            self.assertEqual(status(t, "PANCINGAN"), "LOLOS")

    def test_gaya_bahasa(self):
        self.assertEqual(status("Di era digital, utang makin mudah", "GAYA BAHASA"), "PERIKSA")
        self.assertEqual(status("Utang sekarang gampang banget", "GAYA BAHASA"), "LOLOS")

    def test_kalimat_wajar_lolos(self):
        for t in ["Kalau kamu, pilih lunasi yang mana dulu?", "Aku bagikan ke teman kantor resepnya", "Tulis pendapatmu di komentar",
                  "Produknya sudah aku tag di Reels", "Aku baca semua komentar kalian", "Banyak yang komen mau tidak mau harus utang",
                  "Aku menulis surat"]:
            with self.subTest(t):
                self.assertEqual(status(t, "PANCINGAN"), "LOLOS")

    def test_pembuka(self):
        self.assertEqual(status("Halo semuanya, hari ini bahas utang", "PEMBUKA"), "GAGAL")
        self.assertEqual(status("Gaji 5 juta, utang 50 juta.", "PEMBUKA"), "LOLOS")
        self.assertEqual(status("Hikmah dari utang 50 juta", "PEMBUKA"), "LOLOS")

    def test_afiliasi(self):
        self.assertEqual(status("Panci ini awet", "KETERBUKAAN", afiliasi=True), "GAGAL")
        self.assertEqual(status("Aku dapat komisi kalau kamu beli", "KETERBUKAAN", afiliasi=True), "LOLOS")
        self.assertEqual(status("Review jujur tanpa komisi", "KETERBUKAAN", afiliasi=True), "GAGAL")

    def test_kosong(self):
        self.assertEqual(status("  ", "ISI"), "GAGAL")


if __name__ == "__main__":
    unittest.main()
