---
description: Lima langkah pertama memakai MASEH, dari membuat akun sampai mencatat makanan pertama.
---

# Mulai Cepat

Ikuti lima langkah ini untuk mulai memakai MASEH. Setiap langkah punya penjelasan lengkap di halaman panduannya masing-masing.

## <span class="step-no">1</span> Buat akun dan masuk { #buat-akun-dan-masuk }

![Halaman login MASEH](../assets/screenshots/login.png){ .shot loading=lazy }

Saat pertama kali dibuka, MASEH menampilkan halaman **Welcome back**. Ketuk **Sign Up** di bagian bawah, isi nama, email, dan password, lalu ketuk **Sign Up**.

Setelah pendaftaran berhasil, kamu kembali ke halaman login dengan email yang sudah terisi. Masukkan password, lalu ketuk **Log In**.

Lihat [Akun](akun.md) untuk aturan pengisian nama, email, dan password.

## <span class="step-no">2</span> Lengkapi profil dan preferensi { #lengkapi-profil }

Ketuk ikon :material-account-outline: di kiri atas untuk membuka **My profile**.

- Di **Personal Details**, isi tinggi badan, berat badan, usia, jenis kelamin, dan tingkat aktivitas.
- Di **Food Preferences**, pilih jenis diet dan masakan favorit, lalu tulis bahan yang tidak kamu sukai dan alergimu.

AI memakai data ini saat menyarankan menu, jadi isilah selengkap mungkin. Lihat [Profil](profil.md).

## <span class="step-no">3</span> Atur target harian { #atur-target-harian }

![Form Edit Calories & Nutrients](../assets/screenshots/edit-calories.png){ .shot loading=lazy }

Di **Home**, ketuk lingkaran kalori pada kartu target. Form **Edit Calories & Nutrients** akan terbuka.

Atur kalori harian dengan tombol **−** dan **+**, sesuaikan protein, karbohidrat, dan lemak bila perlu, lalu ketuk **Save**. Lihat [Target Kalori & Nutrisi](target-nutrisi.md).

## <span class="step-no">4</span> Catat makananmu { #catat-makanan }

![Halaman Meals berisi makanan hari ini](../assets/screenshots/meals.png){ .shot loading=lazy }

Buka tab **Meals**, lalu ketuk **Log Meals**. Pilih waktu makan (**Breakfast**, **Lunch**, **Dinner**, atau **Snack**). Setelah itu pilih makanan dari **My meals** atau ketuk **Add new meals** untuk menulis makanan baru.

Sisa kalori dan progres makronutrien langsung diperbarui. Lihat [Meals](meals.md).

## <span class="step-no">5</span> Minta rekomendasi dari AI { #minta-rekomendasi-ai }

![Chat AI memberi rekomendasi menu](../assets/screenshots/chat.png){ .shot loading=lazy }

Ketuk tombol bintang :material-creation: di kanan bawah untuk membuka Chat AI. Tulis permintaanmu, misalnya *"Rekomendasikan menu makan malam tinggi protein"*.

AI membalas dengan sebuah kartu menu. Ketuk **Add to Daily Meals** untuk mencatatnya ke makanan hari ini, atau **Recipe** untuk meminta resepnya. Lihat [Chat AI](chat-ai.md).

## Langkah berikutnya

Jelajahi topik lain di [Ringkasan Panduan](index.md). Jika menemui kendala, baca [FAQ](faq.md) atau [hubungi tim kami](../kontak.md).

??? info "Menjalankan MASEH di perangkatmu sendiri"

    MASEH belum tersedia di Play Store atau App Store. Aplikasi ini dijalankan lewat [Expo Go](https://expo.dev/go) dan membutuhkan server API MASEH yang aktif.

    1. Pasang [Node.js](https://nodejs.org/) versi LTS dan aplikasi **Expo Go** di HP.
    2. Unduh kode sumber dari [repositori GitHub](https://github.com/iqoll/IMPAL-healthy-meal-recommender).
    3. Siapkan database MySQL, lalu jalankan server:

        ```bash
        cd server
        npm install
        npm run dev
        ```

    4. Di terminal lain, jalankan aplikasi:

        ```bash
        cd client
        npm install
        npx expo start
        ```

    5. Pindai kode QR yang muncul dengan Expo Go (Android) atau aplikasi Kamera (iOS).

    Petunjuk lengkap, termasuk isi file `.env` server, ada di README repositori.
