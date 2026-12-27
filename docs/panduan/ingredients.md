---
description: Menyimpan, menyaring, mengurutkan, mengedit, dan menghapus stok bahan makanan.
---

# Ingredients

**Ingredients** adalah daftar bahan makanan yang kamu punya di rumah. Chat AI memakai daftar ini untuk menyarankan menu dari bahan yang tersedia.

## Membuka daftar bahan

![Daftar Ingredients](../assets/screenshots/ingredients.png){ .shot loading=lazy }

Di [Home](home.md), ketuk kartu **Log Ingredients**. Pop up **Ingredients** akan terbuka.

Setiap baris menampilkan nama bahan, kategori, tanggal ditambahkan (misalnya *Added 27 Dec*), serta jumlah dan satuannya.

## Menyaring dan mengurutkan

- **Saring per kategori**: ketuk chip kategori di bagian atas, misalnya **Meat**, **Veggies**, atau **Grains**. Geser deretan chip untuk melihat kategori lainnya. Ketuk **All** untuk menampilkan semua bahan.
- **Urutkan**: ketuk ikon :material-tune-variant: di ujung kanan deretan chip, lalu pilih salah satu urutan:

    | Urutan | Hasil |
    | --- | --- |
    | **Newest** | Bahan yang terakhir ditambahkan tampil paling atas. |
    | **Name A-Z** | Berdasarkan abjad nama bahan. |
    | **Expiring soon** | Bahan yang paling cepat kedaluwarsa tampil paling atas. |

## Menambahkan bahan

![Form New Ingredients](../assets/screenshots/ingredients-form.png){ .shot loading=lazy }

1. Ketuk **Add new ingredients**. Form **New Ingredients** akan terbuka.

    Dari Home, kamu juga bisa langsung membuka form ini dengan mengetuk **Quick log** pada kartu Log Ingredients.

2. Isi data bahan:

    | Kolom | Keterangan |
    | --- | --- |
    | **Ingredient Name** | Wajib diisi, maksimal 100 karakter. |
    | **Category** | Wajib dipilih. Pilihannya Meat, Veggies, Grains, Dairy, Fats, Nuts, Fruits, Herbs & Spices, Seafood, Condiments & Sauces, Sweets & Desserts, Beverages, dan Other. |
    | **Quantity** | Jumlah bahan, 0,01–100.000. |
    | **Unit** | **g**, **kg**, atau **pcs**. |
    | **Expiry date (optional)** | Tanggal kedaluwarsa. Ketuk ikon kalender untuk memilih tanggal. |

3. Ketuk **Save Ingredient**.

Jika kategori belum dipilih, muncul pesan **Choose a category** dan bahan belum disimpan.

## Mengedit dan menghapus bahan

![Geser bahan ke kiri untuk menampilkan Edit dan Delete](../assets/screenshots/ingredients-geser.png){ .shot loading=lazy }

Geser baris bahan ke kiri untuk menampilkan dua tombol:

- **Edit** membuka form **Edit Ingredients**. Ubah datanya, lalu ketuk **Save Ingredient**. Di form ini juga ada tombol **Delete Ingredient**.
- **Delete** menghapus bahan. Konfirmasi dengan **Delete** pada dialog *Delete "nama bahan" from your ingredients?*.

!!! info "Data bahan lama"

    Bahan yang dibuat sebelum ada pilihan kategori tetap ditampilkan. Saat kamu mengeditnya, kamu akan diminta memilih kategori dan satuan yang tersedia.
