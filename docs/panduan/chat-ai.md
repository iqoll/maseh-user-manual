---
description: Meminta rekomendasi menu dan resep dari asisten AI MASEH, lalu mencatatnya ke makanan harian.
---

# Chat AI

![Chat AI memberi rekomendasi menu](../assets/screenshots/chat.png){ .shot loading=lazy }

Asisten AI MASEH membantumu memilih menu sehat. Jawabannya disesuaikan dengan data yang kamu simpan di MASEH:

- jenis diet, masakan favorit, bahan yang tidak disukai, dan alergi dari [Food Preferences](profil.md#food-preferences),
- target kalori dan nutrisi harianmu, dan
- stok bahan makanan di [Ingredients](ingredients.md).

## Membuka chat

Ketuk tombol bintang :material-creation: di kanan bawah layar. Chat terbuka penuh tanpa tab bar. Ketuk :material-chevron-left: di kiri atas untuk kembali ke tab sebelumnya.

## Meminta rekomendasi menu

1. Ketuk kolom **Write your message here...** di bagian bawah.
2. Tulis permintaanmu, lalu ketuk tombol kirim :material-send-outline:.

Contoh permintaan:

- *Rekomendasikan satu menu makan malam tinggi protein, saya tidak punya alergi.*
- *Buatkan sarapan rendah kalori dari bahan yang ada di kulkas.*
- *Menu makan siang vegetarian di bawah 500 kalori.*

Selama AI menyusun jawaban, muncul tulisan **Typing...** dan kolom pesan tidak bisa dipakai. Jawaban AI bisa memerlukan waktu hingga satu menit lebih.

Pesan dikelompokkan per hari dengan penanda tanggal, misalnya **Today, 23 Dec 2026**.

## Kartu menu

Jika kamu meminta menu, AI biasanya menyertakan satu **kartu menu** di bawah jawabannya. Kartu ini berisi:

| Bagian | Isi |
| --- | --- |
| **Judul** | Nama menu, misalnya *Ayam Panggang Madu*. |
| **Calories** | Perkiraan kalori per porsi. |
| **Protein**, **Fats** | Perkiraan gram per porsi. |
| **Time** | Perkiraan waktu memasak. |
| **Hits …% of … protein target** | Seberapa besar menu ini memenuhi target protein untuk waktu makan tersebut. |

Nilai gizi di kartu adalah perkiraan dari AI, bukan hasil pengukuran.

## Menambahkan ke Daily Meals { #menambahkan-ke-daily-meals }

![Tombol berubah menjadi Added to Daily Meals](../assets/screenshots/chat-added.png){ .shot loading=lazy }

Ketuk **Add to Daily Meals** pada kartu menu. Menu dicatat ke makanan **hari ini** pada waktu makan yang disarankan AI, misalnya **Dinner**.

Kamu tetap berada di Chat, dan muncul kartu **Your food is added to daily meals**:

- **OK** menutup kartu. Tombol pada kartu menu berubah menjadi **Added to Daily Meals**.
- **Cancel** membatalkan penambahan, dan tombol kembali menjadi **Add to Daily Meals**.

Menu yang sudah ditambahkan tidak akan tercatat dua kali walau tombolnya ditekan lagi. Saat kamu membuka [Meals](meals.md) setelahnya, halaman itu langsung menampilkan hari ini.

Jika menu tersebut dihapus dari Meals, tombol di kartu kembali menjadi **Add to Daily Meals**.

## Meminta resep

![AI membalas dengan resep](../assets/screenshots/chat-resep.png){ .shot loading=lazy }

Ketuk **Recipe** pada kartu menu. Kolom pesan otomatis terisi permintaan resep untuk menu tersebut, lalu terkirim sendiri.

AI membalas dengan daftar **Bahan** beserta takarannya dan langkah **Cara membuat** yang bernomor. Resep tetap mematuhi alergi, pantangan, dan jenis diet yang kamu simpan.

## Hal yang perlu diperhatikan

!!! warning "AI bukan pengganti tenaga kesehatan"

    Rekomendasi dan nilai gizi dari AI adalah perkiraan. Untuk kondisi medis, kehamilan, atau alergi berat, konsultasikan pola makanmu dengan dokter atau ahli gizi.

- Riwayat chat tidak disimpan di server. Percakapan hilang ketika aplikasi ditutup atau dimuat ulang.
- AI tidak selalu menyertakan kartu menu. Jika kartu tidak muncul, ulangi permintaanmu dengan lebih jelas, misalnya *"Berikan satu menu makan malam"*.
- Kadang AI gagal menjawab dan muncul pesan *"Terjadi kesalahan pada sistem, coba lagi nanti."*, misalnya saat layanan AI sedang sibuk. Tunggu sebentar, lalu kirim ulang pesanmu.
- Setelah balasan yang panjang, daftar chat kadang tidak bergulir sampai pesan terakhir. Gulir ke bawah untuk membacanya.
- Tombol mikrofon :material-microphone-outline: dan menu :material-dots-vertical: di kanan atas belum berfungsi.
