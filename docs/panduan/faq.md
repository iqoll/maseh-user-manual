---
description: Pertanyaan yang sering diajukan tentang MASEH.
---

# FAQ

## Umum

??? question "Apakah MASEH gratis?"

    Ya. MASEH gratis dan tanpa iklan. Aplikasi ini adalah proyek Tugas Besar mata kuliah Implementasi dan Pengujian Perangkat Lunak.

??? question "Di mana saya bisa mengunduh MASEH?"

    MASEH belum tersedia di Play Store atau App Store. Aplikasi dijalankan lewat Expo Go. Lihat bagian *Menjalankan MASEH di perangkatmu sendiri* di [Mulai Cepat](mulai-cepat.md#langkah-berikutnya).

??? question "Kenapa muncul pesan “Gagal terhubung ke server”?"

    MASEH menyimpan semua data di server. Pesan ini muncul jika aplikasi tidak bisa menghubungi server, misalnya karena koneksi internet terputus atau server sedang mati.

    Periksa koneksimu, lalu coba lagi. Jika gagal saat menyimpan, form tetap terbuka dan isianmu tidak hilang. Di halaman Meals, ketuk **Try again** untuk memuat ulang data.

## Akun

??? question "Saya lupa password. Apa yang harus saya lakukan?"

    Fitur **Forgot password?** belum tersedia. [Hubungi tim kami](../kontak.md) untuk bantuan.

??? question "Kenapa pendaftaran saya ditolak?"

    Periksa pesan merah di bawah setiap kolom. Nama hanya boleh huruf dan spasi (3–50 karakter), dan password minimal 8 karakter yang berisi huruf besar, huruf kecil, serta angka. Satu email juga hanya bisa dipakai untuk satu akun. Lihat [Daftar akun baru](akun.md#daftar-akun-baru).

??? question "Apakah data saya hilang jika saya log out?"

    Tidak. Datamu tersimpan di server dan muncul lagi saat kamu masuk kembali dengan akun yang sama.

## Makanan dan target

??? question "Apakah menu dari AI otomatis tercatat?"

    Tidak. Menu baru tercatat setelah kamu mengetuk **Add to Daily Meals** pada kartu menu. Menu itu dicatat untuk hari ini. Lihat [Menambahkan ke Daily Meals](chat-ai.md#menambahkan-ke-daily-meals).

??? question "Saya tidak sengaja menambahkan makanan. Bagaimana membatalkannya?"

    Ketuk **Cancel** pada kartu sukses yang muncul sesaat setelah makanan ditambahkan. Jika kartunya sudah ditutup, hapus makanan itu dari [Meals](meals.md#menghapus-makanan).

??? question "Bagaimana mencatat makanan untuk hari kemarin?"

    Di [Meals](meals.md#memilih-tanggal), ketuk :material-chevron-left: sampai tanggal yang diinginkan tampil, lalu ketuk **Log Meals**.

??? question "Kenapa angka protein, karbohidrat, atau lemak saya 0?"

    Kolom **Protein**, **Carbs**, dan **Fats** di form makanan boleh dikosongkan, dan kolom yang kosong dihitung 0 g. Isi kolom itu agar progres makronutrien akurat. Kamu bisa mengubahnya kapan saja lewat [Edit Meal](meals.md#mengedit-makanan).

??? question "Apa arti titik hijau dan oranye di Calendar?"

    Hijau berarti **Goal met**, yaitu total kalori 90–110% dari target. Oranye muda berarti **Partial**, yaitu ada catatan tetapi di luar rentang itu. Lingkaran kosong berarti belum ada catatan. Lihat [Arti titik status](calendar.md#arti-titik-status).

??? question "Kenapa target minum saya berubah sendiri?"

    Selama kamu belum pernah mengatur target minum, MASEH menghitungnya dari berat badanmu (35 ml per kg). Jika berat badanmu berubah, target ikut berubah. Atur target sendiri di [Health](health.md#mengatur-target-minum) agar angkanya tetap.

## Chat AI

??? question "Kenapa AI tidak memberi kartu menu?"

    AI kadang hanya membalas dengan teks. Ulangi permintaanmu dengan lebih jelas, misalnya *"Berikan satu menu makan malam tinggi protein"*.

??? question "Kenapa AI lama menjawab atau gagal menjawab?"

    MASEH memakai layanan AI pihak ketiga yang kadang sibuk. Satu jawaban bisa memerlukan waktu hingga satu menit lebih. Jika gagal, tunggu sebentar lalu kirim ulang pesanmu.

??? question "Apakah rekomendasi AI aman untuk alergi saya?"

    AI diarahkan untuk menghindari alergen dan bahan yang kamu tulis di [Food Preferences](profil.md#food-preferences), tetapi hasilnya tetap bisa keliru. Selalu periksa ulang bahan sebelum memasak, dan konsultasikan dengan tenaga kesehatan untuk alergi berat.

??? question "Kenapa riwayat chat saya hilang?"

    Riwayat chat tidak disimpan di server, sehingga percakapan hilang ketika aplikasi ditutup atau dimuat ulang. Menu yang sudah kamu tambahkan ke Daily Meals tetap tersimpan.

## Fitur yang belum tersedia

??? question "Apakah saya bisa mengganti foto profil?"

    Belum. Tombol **+** pada foto profil masih menampilkan pesan bahwa fitur ini belum tersedia.

??? question "Kenapa halaman Notification selalu kosong?"

    MASEH belum mengirim notifikasi. Sakelar **Notifications** di profil juga belum berpengaruh.

??? question "Apakah feedback saya sampai ke tim?"

    Belum. Halaman **Send Feedback** belum tersambung ke server. Sementara ini, kirim masukan lewat halaman [Kontak](../kontak.md).

??? question "Apakah ada input suara di Chat AI?"

    Belum. Tombol mikrofon di kolom chat belum berfungsi.
