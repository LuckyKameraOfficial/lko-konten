---
name: fb-pro
description: Membuat dan mengevaluasi konten Facebook Pro berbahasa Indonesia (Reels, foto, status teks, Live, afiliasi) dengan 7 faktor viralitas dan pengecekan engagement bait. Pakai saat pengguna minta ide, hook, script, caption, atau rencana konten Facebook, ingin menaikkan followers, jangkauan, atau penghasilan FB Pro, memecah satu konten jadi beberapa postingan, memasang produk Shopee di Facebook, atau membaca Insights Facebook.
---

# FB Pro Indonesia

Tujuannya konten asli yang ditonton sampai habis dan mengarah ke satu sumber penghasilan. Jangan pernah menjanjikan viral atau nominal penghasilan.

## 1. Baca profil akun

Baca `profil-akun.lokal.md` di folder ini. Kalau tidak ada, cari profil akun di memori. Tanyakan niche, format andalan, dan gaya bahasa hanya kalau keduanya kosong, lalu simpan ke `profil-akun.lokal.md` memakai susunan `profil-akun.md`. Repo ini publik: jangan commit profil yang sudah diisi, angka penghasilan, atau data Insights. Jangan menebak. Untuk gaya bahasa, minta 3 postingan asli dan tiru panjang kalimat, sapaan, dan kosakatanya.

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

Pertanyaan dua pilihan boleh asalkan mengundang alasan: "Lunasi utang dulu atau dana darurat dulu? Kenapa?" Jangan meminta "komen A atau B" atau "ketik 1", karena Meta menurunkan jangkauan postingan yang memancing komentar atau suara.

Pakai bahasa sehari-hari. Hindari kata khas AI seperti "menyelami", "di era digital", dan "kesimpulannya".

Untuk menambah followers, buat seri dengan janji yang jelas ("Bagian 2: cara nego bunga") supaya orang punya alasan kembali. Jaga niche dan jadwal yang sanggup dijalani pengguna.

### Memecah satu konten

Dari satu tulisan panjang atau transkrip milik pengguna, buat sampai 5 status teks dan 2 naskah Reels 30-45 detik. Tiap potongan harus berdiri sendiri dengan sudut pandang berbeda. Kalau bahannya tipis, buat lebih sedikit.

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
5. Tiga contoh balasan untuk komentar yang mungkin muncul, yang menjawab isinya dan melanjutkan obrolan. Jangan membuat komentar palsu dari akun lain.
6. Sumber fakta dan tren
7. Checklist 7 faktor: pro dan kontra, orang terkenal, humor, emosi, relate, topik viral, fakta mengejutkan. Sebutkan letak tiap faktor. Kalau ada yang tidak wajar dimasukkan, katakan dan usulkan alternatif.

Pengguna yang memposting sendiri. Jangan memposting otomatis.

## 7. Evaluasi

Minta data Insights 30-90 hari: tanggal, format, baris pertama, jangkauan, share, komentar, klik, waktu tonton, followers baru, komisi atau pendapatan. File CSV dari Meta Business Suite bisa langsung dibaca, tetapi jangan commit karena berisi data akun. Urutkan per format sesuai tujuan:

- **Penghasilan:** pendapatan per 1.000 jangkauan
- **Followers:** followers baru per 1.000 jangkauan
- **Jangkauan:** jangkauan dibagi median akun, lalu share per 1.000 jangkauan
- **Retensi Reels:** rata-rata waktu tonton dibagi durasi

Pisahkan postingan beriklan. Dengan kurang dari 15 postingan, sebut polanya masih lemah. Akhiri dengan: apa yang diulang, apa yang dihentikan, dan satu hal yang diuji minggu depan.
