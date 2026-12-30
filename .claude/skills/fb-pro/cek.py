#!/usr/bin/env python3
"""Cek caption Facebook berbahasa Indonesia. Tanpa internet, tanpa dependensi.

Pakai: python3 cek.py caption.txt [--afiliasi]   (atau "-" untuk stdin)
Kode keluar: 0 lolos, 1 ada yang GAGAL.
"""
import argparse
import re
import sys

TEMAN = r"(?:teman|temen|sahabat|saudara|keluarga|pasangan|orang|bestie)\w*"
BUKAN_SAYA = r"(?<!aku )(?<!saya )(?<!kami )(?<!kita )(?<!gue )(?<!mau )(?<!akan )"
BAIT = [
    ("pancingan like", r"\b(?:like|jempol|love)\s*(?:,|&|dan|\+)\s*(?:share|komen|comment|follow|bagikan|subscribe)"),
    ("pancingan like", r"\b(?:klik|kasih|tekan|jangan lupa|bantu)\s+(?:tombol\s+)?(?:like|love|jempol)\b"),
    ("pancingan like", r"\blike\s+(?:kalau|kalo|jika|bila)\b"),
    ("pancingan share", BUKAN_SAYA + r"\b(?:share|bagikan|sebarkan)\s+(?:ya\b|kalau\b|kalo\b|jika\b|sebelum\b|(?:postingan|video|reels?)\s+ini|ini\s+ke\b|ke\s+" + TEMAN + ")"),
    ("pancingan tag", r"\b(?:tag|mention|tandai)\s+(?:\d+\s+)?" + TEMAN),
    ("pancingan komentar", r"\b(?:komen|comment|komentar|ketik|tulis)\s+(?:kata\s+)?(?:[\"'“‘]\s*\w+|(?:amin|aamiin|mau|ya|yes|info|hadir)\b(?!\s+(?:tidak|nggak|enggak)))"),
]
# Kata kunci huruf besar, misalnya: komen LINK
BAIT_KAPITAL = r"\b(?:[Kk]omen|KOMEN|[Kk]omentar|[Kk]etik|KETIK|[Tt]ulis)\s+(?:kata\s+)?[A-Z]{2,}\b"
BASI = r"^\W*(?:(?:halo|hallo|hai|hi|hey|assalamu\W?alaikum)\b|selamat (?:pagi|siang|sore|malam)|(?:di|pada) (?:video|postingan|kesempatan) (?:kali )?ini|kali ini (?:aku|saya|kita)|kembali lagi)"
# Pilihan sebagai suara, misalnya: komen A atau B, ketik 1
BAIT_PILIHAN = r"\b(?:[Kk]omen|KOMEN|[Kk]omentar|[Kk]etik|KETIK)\s+(?:[A-Z]|\d)\b(?!\s*(?:orang|kali|juta|ribu|x\b))"
KATA_AI = r"\b(?:menyelami|di era (?:digital|modern)|kesimpulannya|sebagai kesimpulan|tak dapat dipungkiri|tidak dapat dipungkiri|mari kita (?:bahas|simak|telusuri))\b"
KOMISI = r"#iklan\b|\b(?:komisi|link afiliasi|konten afiliasi|kerja sama berbayar|kemitraan berbayar)\b"
TANPA_KOMISI = r"\b(?:tanpa|tidak (?:dapat|ada|menerima)|bukan)\s+(?:komisi|link afiliasi|konten afiliasi)\b"


def cek(teks, afiliasi=False, batas=150):
    """Kembalikan daftar (status, nama, keterangan)."""
    teks = teks.strip()
    if not teks:
        return [("GAGAL", "ISI", "caption kosong")]
    hasil = []
    temuan = [(n, m.group(0)) for n, p in BAIT for m in re.finditer(p, teks, re.I)]
    if not any(n == "pancingan komentar" for n, _ in temuan):
        temuan += [("pancingan komentar", m.group(0)) for m in re.finditer(BAIT_KAPITAL, teks)]
    temuan += [("pancingan pilihan", m.group(0)) for m in re.finditer(BAIT_PILIHAN, teks)]
    ket = "; ".join(f'{n}: "{k}"' for n, k in temuan)
    hasil.append(("GAGAL", "PANCINGAN", ket) if temuan else ("LOLOS", "PANCINGAN", "tidak ada pola yang dikenali"))

    baris = teks.splitlines()[0].strip()
    m = re.search(BASI, baris, re.I)
    hasil.append(("GAGAL", "PEMBUKA", f'pembuka basi: "{m.group(0).strip()}"') if m else ("LOLOS", "PEMBUKA", "langsung ke isi"))
    hasil.append(("PERIKSA" if len(baris) > batas else "LOLOS", "BARIS PERTAMA", f"{len(baris)} karakter, patokan {batas}"))

    ai = [m.group(0) for m in re.finditer(KATA_AI, teks, re.I)]
    hasil.append(("PERIKSA", "GAYA BAHASA", "terdengar kaku: " + ", ".join(ai)) if ai else ("LOLOS", "GAYA BAHASA", "tidak ada kata kaku dari daftar"))
    tagar = len(re.findall(r"(?<!\w)#\w+", teks))
    hasil.append(("PERIKSA" if tagar > 3 else "LOLOS", "TAGAR", f"{tagar} tagar"))
    tautan = len(re.findall(r"https?://|\bwww\.", teks, re.I))
    hasil.append(("PERIKSA" if tautan else "LOLOS", "TAUTAN", f"{tautan} tautan di caption"))
    if afiliasi:
        ada = re.search(KOMISI, re.sub(TANPA_KOMISI, "", teks, flags=re.I), re.I)
        hasil.append(("LOLOS", "KETERBUKAAN", "komisi/iklan disebut") if ada else ("GAGAL", "KETERBUKAAN", "sebutkan bahwa Anda bisa mendapat komisi"))
    return hasil


def main():
    p = argparse.ArgumentParser(description="Cek caption Facebook berbahasa Indonesia")
    p.add_argument("file", help='file caption, atau "-" untuk stdin')
    p.add_argument("--afiliasi", action="store_true", help="wajibkan keterangan komisi")
    a = p.parse_args()
    if a.file == "-":
        teks = sys.stdin.read()
    else:
        with open(a.file, encoding="utf-8") as f:
            teks = f.read()
    hasil = cek(teks, a.afiliasi)
    for s, n, k in hasil:
        print(f"{s:8}{n:15}{k}")
    gagal = sum(s == "GAGAL" for s, _, _ in hasil)
    print(f"HASIL: {gagal} gagal" if gagal else "HASIL: lolos cek pola")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
