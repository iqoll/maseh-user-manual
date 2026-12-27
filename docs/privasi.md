---
title: Kebijakan Privasi
description: Data apa yang disimpan MASEH, untuk apa, dan dengan siapa data itu dibagikan.
---

# Kebijakan Privasi

*Terakhir diperbarui 27 Desember 2026*

MASEH adalah proyek Tugas Besar mahasiswa. Halaman ini menjelaskan data yang disimpan aplikasi, kegunaannya, dan dengan siapa data itu dibagikan.

## Data yang disimpan di server

Data berikut disimpan di database server MASEH agar aplikasi bisa berfungsi:

| Data | Isi | Kegunaan |
| --- | --- | --- |
| **Akun** | Nama, email, dan password | Masuk ke aplikasi dan menampilkan namamu. Password disimpan dalam bentuk hash (bcrypt), bukan teks aslinya. |
| **Personal Details** | Nomor telepon, usia, jenis kelamin, tinggi, berat, target kalori, tujuan diet, dan tingkat aktivitas | Ditampilkan di profil, dan berat badan dipakai untuk menghitung target minum. |
| **Food Preferences** | Jenis diet, masakan favorit, bahan yang tidak disukai, dan alergi | Menyesuaikan rekomendasi AI. |
| **Catatan harian** | Makanan, My meals, target nutrisi, berat badan, dan minum air | Ditampilkan di Home, Meals, Calendar, dan Health. |
| **Ingredients** | Nama bahan, kategori, jumlah, satuan, dan tanggal kedaluwarsa | Menampilkan stok bahan dan menyesuaikan rekomendasi AI. |

## Data yang disimpan di perangkat

MASEH menyimpan token sesi login di perangkatmu agar kamu tidak perlu masuk ulang setiap kali membuka aplikasi. Di Android dan iOS, token disimpan di penyimpanan aman (`expo-secure-store`). Di versi web, token disimpan di `localStorage` peramban. Token berlaku selama 7 hari dan dihapus saat kamu log out.

## Data yang dikirim ke layanan AI

Untuk membuat jawaban, server MASEH mengirim data berikut ke [OpenRouter](https://openrouter.ai/), layanan AI pihak ketiga:

- pesan yang kamu tulis dan riwayat percakapan yang sedang terbuka,
- Food Preferences, termasuk alergi,
- target kalori dan nutrisi, serta
- daftar bahan di Ingredients beserta jumlah dan tanggal kedaluwarsanya.

Nama, email, password, nomor telepon, usia, jenis kelamin, tinggi, dan berat badan **tidak** dikirim ke layanan AI. Penanganan data di sisi OpenRouter mengikuti kebijakan privasi OpenRouter dan penyedia modelnya.

Riwayat chat tidak disimpan di database MASEH.

## Yang tidak kami lakukan

- MASEH tidak menampilkan iklan.
- MASEH tidak memakai layanan analitik atau pelacak.
- Data tidak dijual atau dibagikan kepada pihak lain selain layanan AI di atas.

## Mengelola dan menghapus data

Kamu bisa mengubah atau menghapus sendiri catatan makanan, bahan makanan, Food Preferences, dan isian Personal Details lewat aplikasi.

Menghapus akun beserta seluruh datanya belum bisa dilakukan dari aplikasi. [Hubungi tim kami](kontak.md) jika kamu ingin akunmu dihapus.

## Perubahan kebijakan

Kebijakan ini bisa berubah seiring pengembangan aplikasi. Tanggal pembaruan terakhir tercantum di bagian atas halaman.
