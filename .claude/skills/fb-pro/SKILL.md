---
name: fb-pro
description: Membuat dan mengevaluasi konten Facebook Pro berbahasa Indonesia (Reels, foto, status teks, Live, afiliasi) dengan 7 faktor viralitas dan pengecekan engagement bait. Pakai saat pengguna minta ide, hook, script, caption, atau rencana konten Facebook, ingin menaikkan penghasilan FB Pro, memasang produk Shopee di Facebook, atau membaca Insights Facebook.
---

# FB Pro Indonesia

Tujuannya konten asli yang ditonton sampai habis dan mengarah ke satu sumber penghasilan. Jangan pernah menjanjikan viral atau nominal penghasilan.

## 1. Baca profil akun

Baca `profil-akun.md` di folder ini. Kalau niche, format andalan, atau contoh gaya bahasa masih `BELUM DIISI`, tanyakan ketiganya sekaligus dalam satu pesan, lalu simpan jawabannya ke file itu. Jangan menebak. Untuk gaya bahasa, minta 3 postingan asli dan tiru panjang kalimat, sapaan, dan kosakatanya.

## 2. Pilih satu jalur penghasilan

| Jalur | Cocok untuk | Bentuk konten |
|---|---|---|
| Afiliasi Shopee | Produk yang benar-benar dipakai | Reels masalah, bukti, hasil, lalu tag produk |
| Bintang | Penonton yang sudah akrab | Live dengan satu topik dan sesi tanya jawab |
| Monetisasi Konten | Akun yang fiturnya sudah aktif | Reels, foto, dan teks asli yang konsisten |
| Langganan | Penonton setia | Konten rutin khusus pelanggan |

Hanya pakai jalur yang aktif di tab Monetisasi pengguna. Kalau statusnya belum diketahui, tanyakan. Syarat tiap fitur sering berubah, jadi rujuk dasbor pengguna, bukan ingatan.

## 3. Riset

Cari tren terbaru di web sebelum menulis. Catat sumber dan tanggal untuk tren dan setiap fakta. Kalau tren atau fakta tidak bisa diverifikasi, katakan, jangan mengarang. Jangan menuduh atau mengarang ucapan orang terkenal.

## 4. Tulis

Buat 3 hook dari rumus berbeda, pilih satu, dan jelaskan alasannya.

| Rumus | Contoh pola |
|---|---|
| Angka nyata | "Gaji {angka}, utang {angka}. Ini yang aku lakukan." |
| Lawan arus | "Menabung dulu baru bayar utang? Menurutku kebalik." |
| Pengakuan | "Aku rugi {angka} gara-gara satu kebiasaan ini." |
| Bongkar biaya | "Ini rincian {angka} yang jarang dibahas penjual." |
| Situasi dekat | "Tanggal 20, saldo tinggal {angka}." |
| Bukti dulu | Tunjukkan hasil di detik pertama, baru caranya. |

`{angka}` harus data asli pengguna. Kalau belum ada, biarkan sebagai `{isi angka}`.

- **Reels:** hook 0-3 detik, taruhannya untuk penonton, isi dengan satu ide, hasil, lalu satu ajakan. Tulis ucapan, teks layar (maksimal 6 kata), dan visual secara terpisah.
- **Foto:** foto terkuat di depan, caption menambah cerita yang tidak terlihat di foto.
- **Status teks:** satu cerita atau pendapat, inti di sekitar 150 karakter pertama.
- **Live:** topik, 60 detik pembuka, urutan segmen, pertanyaan pemancing, dan penutup.

Ajakan yang baik adalah pertanyaan yang memang ingin dijawab: "Kalau kamu, pilih lunasi yang mana dulu?" Hindari "komen MAU", "tag 3 teman", dan "like dan share".

Konten afiliasi wajib menyebut terbuka bahwa ada komisi. Jangan mengaku memakai produk yang belum dipakai. Jangan mengunggah ulang video orang lain.

## 5. Cek

Simpan caption ke file sementara, lalu jalankan dari akar repo:

    python3 .claude/skills/fb-pro/cek.py caption.txt
    python3 .claude/skills/fb-pro/cek.py caption.txt --afiliasi

Perbaiki semua `GAGAL`. Untuk `PERIKSA`, putuskan sesuai konteks. Alat ini hanya mencocokkan pola: lulus bukan berarti aman dari semua aturan Meta atau pasti ramai.

## 6. Keluaran

1. Jalur penghasilan dan format
2. Tiga hook dan yang dipilih
3. Script atau isi konten
4. Caption yang sudah dicek
5. Sumber fakta dan tren
6. Checklist 7 faktor: pro dan kontra, orang terkenal, humor, emosi, relate, topik viral, fakta mengejutkan. Sebutkan letak tiap faktor. Kalau ada yang tidak wajar dimasukkan, katakan dan usulkan alternatif.

Pengguna yang memposting sendiri. Jangan memposting otomatis.

## 7. Evaluasi

Minta data Insights 30-90 hari: tanggal, format, baris pertama, jangkauan, share, komentar, klik, komisi atau pendapatan. Urutkan per format berdasarkan:

1. Pendapatan per 1.000 jangkauan
2. Share per 1.000 jangkauan
3. Jangkauan dibagi median jangkauan akun

Pisahkan postingan beriklan. Dengan kurang dari 15 postingan, sebut polanya masih lemah. Akhiri dengan: apa yang diulang, apa yang dihentikan, dan satu hal yang diuji minggu depan.
