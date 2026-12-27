---
title: Versi 1.0.0
description: Catatan rilis MASEH versi 1.0.0.
---

# Versi 1.0.0

*Dirilis 25 Desember 2026*

Rilis pertama MASEH sebagai aplikasi lengkap yang tersambung ke server dan database.

## Fitur

- **Akun**: daftar, masuk, tetap masuk setelah aplikasi ditutup, dan keluar. Data nama, email, dan password diperiksa di aplikasi maupun di server.
- **Home**: sapaan dengan nama pengguna, kartu target harian, jalan pintas ke Ingredients, dan pembaruan berat badan.
- **Target Kalori & Nutrisi**: mengatur target kalori, protein, karbohidrat, dan lemak dari Home atau Meals.
- **Meals**: mencatat makanan per waktu makan, menyimpan makanan ke My meals, mengedit, menghapus dengan geser, dan berpindah tanggal.
- **Chat AI**: rekomendasi menu berdasarkan preferensi, alergi, target nutrisi, dan stok bahan, kartu menu dengan tombol **Add to Daily Meals**, dan tombol **Recipe** untuk meminta resep.
- **Calendar**: status harian per bulan (Goal met, Partial, Not logged) dan pop up Menu Details.
- **Health**: kutipan harian, pencatatan minum air dengan tombol cepat, dan target hidrasi yang bisa diatur.
- **Ingredients**: daftar bahan dengan kategori, satuan, tanggal kedaluwarsa, filter, dan urutan.
- **Profil**: Personal Details (termasuk usia, jenis kelamin, tujuan diet, dan tingkat aktivitas), Food Preferences, halaman Feedback, sakelar Notifications, dan Log out.
- **Lainnya**: splash screen MASEH, halaman Notification, dan kartu sukses dengan tombol **Cancel** setelah makanan ditambahkan.

## Riwayat pengembangan

| Tanggal | Perubahan |
| --- | --- |
| 25 Okt – 2 Nov 2026 | Implementasi class diagram, server API pertama, dan fitur login. |
| 15 Nov 2026 | Form registrasi dengan validasi RegEx di aplikasi dan server. |
| 10–11 Des 2026 | Halaman Profile, Personal Details, dan tampilan baru Home serta tab bar. |
| 13–14 Des 2026 | Halaman Meals, Food Preferences, pop up Log Food, dan Chat AI yang tersambung ke layanan AI. |
| 17 Des 2026 | Halaman Health, Ingredients, Update Weight, Calendar, dan form makanan baru. |
| 20–21 Des 2026 | Penyimpanan makanan, preferensi, hidrasi, dan target ke database, halaman Feedback, serta form Edit Calories & Nutrients. |
| 21 Des 2026 | Dokumen uji perangkat lunak (DUPL), unit test, dan uji UI otomatis. |
| 23 Des 2026 | Halaman Notification, kartu sukses, splash screen, dan perbaikan penyimpanan Personal Details. |
| 25 Des 2026 | Kartu sukses dan tombol Recipe di Chat AI, serta pilihan Gender di Personal Details. |

## Masalah yang diketahui

- Chat AI kadang hanya membalas teks tanpa kartu menu, terutama saat model AI utama tidak tersedia.
- Jawaban AI yang panjang, misalnya resep, kadang terpotong. Akibatnya muncul pesan *"Terjadi kesalahan pada sistem, coba lagi nanti."* Kirim ulang permintaanmu jika ini terjadi.
- Setelah balasan AI yang panjang, daftar chat kadang tidak bergulir sampai pesan terakhir. Gulir ke bawah secara manual untuk melihatnya.
- Untuk akun yang belum pernah menyimpan target, target protein pada kartu menu AI adalah perkiraan AI, bukan dihitung dari target bawaan.
- Di versi web, pop up **Edit Hydration Target** tidak tertutup jika digeser ke bawah dengan mouse sambil menyeleksi teks. Dengan sentuhan di HP, pop up tertutup dengan benar.

## Belum tersedia

Lupa password, ganti foto profil, pengiriman Feedback ke server, notifikasi, input suara, dan menu opsi di Chat AI.
