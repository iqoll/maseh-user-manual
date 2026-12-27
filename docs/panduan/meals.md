---
description: Mencatat, mengedit, dan menghapus makanan harian di halaman Meals.
---

# Meals

![Halaman Meals](../assets/screenshots/meals.png){ .shot loading=lazy }

Tab **Meals** menampilkan semua makanan yang kamu catat pada satu tanggal, dikelompokkan per waktu makan.

## Memilih tanggal

Tanggal yang sedang ditampilkan ada di bagian atas, misalnya **27 December 2026**. Ketuk :material-chevron-left: untuk mundur sehari, atau :material-chevron-right: untuk maju sehari.

Makanan baru selalu dicatat pada tanggal yang sedang ditampilkan. Kamu bisa mundur ke hari kemarin untuk mencatat makanan yang lupa dicatat.

## Membaca sisa kalori

Setengah lingkaran di bagian atas menunjukkan **KCAL LEFT**, yaitu sisa kalori dari target harianmu. Semakin banyak yang kamu makan, semakin penuh garis oranyenya.

Di bawahnya:

- **/2000 Kcal** menampilkan target kalori harian. Ketuk ikon pensil :material-pencil-outline: untuk mengubahnya. Lihat [Target Kalori & Nutrisi](target-nutrisi.md).
- Kartu **Protein**, **Carbs**, dan **Fats** menampilkan gram yang sudah dikonsumsi dibanding targetnya.

## Daftar makanan

![Meals pada hari yang belum ada catatan](../assets/screenshots/meals-kosong.png){ .shot loading=lazy }

Bagian **My meals of the day** menampilkan makanan per kelompok **Breakfast**, **Lunch**, **Dinner**, dan **Snack**. Setiap baris memuat nama makanan dan total kalorinya.

Jika belum ada catatan pada tanggal itu, muncul tulisan **No meals logged for this day yet.**

## Mencatat makanan { #mencatat-makanan }

![Pop up Log Food dengan daftar My meals](../assets/screenshots/log-food.png){ .shot loading=lazy }

Ketuk **Log Meals** di samping judul **My meals of the day**. Pop up **Log Food** akan terbuka.

Di bagian atas, pilih waktu makan: **Breakfast**, **Lunch**, **Dinner**, atau **Snack**. Setelah itu, pilih salah satu dari dua cara berikut.

### Dari My meals

Bagian **My meals** menampilkan makanan yang pernah kamu simpan, lengkap dengan kalorinya per porsi (**Kcal / Portion**). Ketuk **+** pada makanan yang diinginkan, dan makanan itu langsung tercatat pada waktu makan yang dipilih.

Jika daftarnya masih kosong, muncul tulisan *No saved meals yet. Add a new meal and tick "Save to my meals".* Makanan yang kamu simpan dengan nama yang sama akan menggantikan versi lamanya.

### Menambahkan makanan baru

![Form New Meals](../assets/screenshots/log-food-baru.png){ .shot loading=lazy }

1. Ketuk **Add new meals**. Form **New Meals** akan terbuka.
2. Isi data makanan:

    | Kolom | Keterangan |
    | --- | --- |
    | **Food Name** | Wajib diisi, maksimal 150 karakter. |
    | **Calories** | Kalori **per porsi**, 0–5000 kcal. |
    | **Portion** | Jumlah porsi yang dimakan, 0,1–20. |
    | **Protein**, **Carbs**, **Fats** | Gram per porsi, 0–1000 g. Boleh dikosongkan. |

3. Biarkan **Save to my meals** tercentang agar makanan ini tersimpan di My meals dan bisa dipilih lagi lain kali. Centangnya aktif secara bawaan. Ketuk centang itu jika makanan ini tidak perlu disimpan.
4. Ketuk tombol **Add to** sesuai waktu makan, misalnya **Add to Lunch**.

Total kalori yang tercatat adalah kalori per porsi dikalikan jumlah porsi. Contohnya, 200 kcal × 2 porsi = 400 kcal.

!!! tip "Angka desimal"

    Kamu bisa memakai koma atau titik untuk angka desimal, misalnya `1,5` atau `1.5`.

## Kartu sukses

![Kartu sukses setelah makanan ditambahkan](../assets/screenshots/meals-sukses.png){ .shot loading=lazy }

Setelah makanan baru tersimpan, muncul kartu **Your food is added to daily meals**.

- Ketuk **OK** untuk menutup kartu.
- Ketuk **Cancel** untuk membatalkan. Makanan yang baru ditambahkan akan dihapus lagi.

## Mengedit makanan

![Form Edit Meal](../assets/screenshots/meals-edit.png){ .shot loading=lazy }

1. Ketuk makanan di daftar. Pop up **Edit Meal** akan terbuka.
2. Ubah waktu makan dengan memilih chip **Breakfast**, **Lunch**, **Dinner**, atau **Snack**.
3. Ubah **Food Name**, **Calories**, **Portion**, **Protein (g)**, **Carbs (g)**, atau **Fats (g)**. Aturannya sama dengan [form makanan baru](#menambahkan-makanan-baru).
4. Ketuk **Save Changes**.

Form ini menampilkan nilai **per porsi**. Total kalori di daftar dihitung ulang dari kalori dan porsi yang baru.

## Menghapus makanan { .clear }

![Geser makanan ke kiri untuk menampilkan Edit dan Delete](../assets/screenshots/meals-geser.png){ .shot loading=lazy }

Ada dua cara menghapus makanan:

- **Geser** baris makanan ke kiri, lalu ketuk **Delete**.
- Buka **Edit Meal**, lalu ketuk **Delete Meal**.

Konfirmasi dengan menekan **Delete** pada dialog *Delete "nama makanan" from your meals?*. Pilih **Cancel** jika tidak jadi menghapus.

Hanya satu baris yang bisa terbuka dalam satu waktu. Geser baris itu ke kanan atau mulai menggulir layar untuk menutupnya. Tombol **Edit** pada baris yang digeser membuka form [Edit Meal](#mengedit-makanan).

## Jika server tidak terhubung

Jika data gagal dimuat, Meals menampilkan pesan **Gagal terhubung ke server. Pastikan backend aktif.** beserta tombol **Try again**. Ketuk **Try again** setelah koneksi kembali.

Jika penyimpanan gagal, form tetap terbuka dan isianmu tidak hilang, jadi kamu bisa langsung mencoba lagi.
