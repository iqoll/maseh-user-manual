# Panduan Pengguna MASEH

Situs panduan pengguna (user manual) untuk aplikasi MASEH. Dibuat dengan [MkDocs](https://www.mkdocs.org/) dan tema [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/). Keduanya gratis dan open source dengan lisensi MIT.

## Menjalankan di laptop

Butuh Python 3.9 atau lebih baru.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve
```

Buka http://127.0.0.1:8000. Halaman otomatis dimuat ulang setiap kali file di `docs/` disimpan.

Untuk menghasilkan situs statis di folder `site/`:

```powershell
mkdocs build --strict
```

Opsi `--strict` membuat build gagal jika ada tautan atau `#anchor` yang rusak.

## PDF panduan

Setiap `mkdocs build` juga membuat satu PDF berisi semua halaman di bagian Panduan: sampul, daftar isi bernomor halaman, lalu satu bab per halaman panduan. File ada di `site/unduh/panduan-pengguna-maseh.pdf` dan ikut terbit bersama situs. Tombol **Unduh panduan lengkap (PDF)** ada di Beranda dan di Ringkasan Panduan.

PDF dicetak dengan Google Chrome lewat [Playwright](https://playwright.dev/python/). Jika Chrome tidak terpasang, jalankan sekali:

```powershell
python -m playwright install chromium
```

| Perintah | PDF |
| --- | --- |
| `mkdocs build` | dibuat (sekitar 15 detik) |
| `mkdocs serve` | dibuat sekali saat serve dimulai, lalu dipakai ulang setiap muat ulang. Jalankan ulang serve untuk memperbarui isinya. |
| `$env:MASEH_PDF = "1"; mkdocs serve` | dicetak ulang setiap kali situs dimuat ulang (lebih lambat) |
| `$env:MASEH_PDF = "0"; mkdocs build` | tidak dibuat |

- **Judul, subjudul, versi aplikasi, dan lokasi file** diatur di `extra.pdf` pada `mkdocs.yml`. Tanggal di sampul adalah tanggal build.
- **Tampilan PDF** ada di `pdf/pdf.css`, sampulnya di `pdf/cover.tpl`, dan proses ekspornya di `pdf/export.py`. Gaya ini hanya dipakai saat mencetak PDF, jadi tidak mengubah tampilan situs.
- **Teks khusus**: tambahkan `{ .web-only }` di akhir paragraf yang hanya cocok untuk situs (misalnya yang menyebut kolom pencarian), atau `{ .pdf-only }` untuk paragraf yang hanya muncul di PDF.
- **Tautan ke halaman di luar Panduan** (misalnya Kontak) tampil sebagai teks biasa di PDF. Jika `site_url` sudah diisi, tautan itu mengarah ke situs.
- Jika ada isi yang lebih lebar dari kertas A4 (misalnya tabel atau gambar baru), build menampilkan peringatan, karena Chrome akan mengecilkan seluruh isi PDF.

Semua halaman gabungan juga bisa dibuka di browser di `/cetak-panduan/`.

## Struktur

```text
mkdocs.yml                 # judul, tema, warna, dan urutan menu (nav)
docs/
├── index.md               # Beranda
├── panduan/               # Halaman panduan per fitur, Glosarium, FAQ
├── rilis/                 # Catatan rilis
├── privasi.md
├── kontak.md
├── assets/
│   ├── images/            # logo dan favicon
│   └── screenshots/       # screenshot aplikasi (390×844)
└── stylesheets/extra.css  # warna MASEH dan gaya screenshot
pdf/
├── export.py              # hook MkDocs yang membuat PDF panduan
├── pdf.css                # tampilan PDF (A4, nomor halaman, sampul)
└── cover.tpl              # sampul PDF
```

## Menambah atau mengubah konten

- **Halaman baru**: buat file `.md` di `docs/panduan/`, lalu daftarkan di bagian `nav` pada `mkdocs.yml`.
- **Screenshot**: simpan PNG di `docs/assets/screenshots/`, lalu tulis di awal bagian yang dijelaskannya:

  ```markdown
  ![Keterangan gambar](../assets/screenshots/nama-file.png){ .shot loading=lazy }
  ```

  Gambar tampil di kanan teks pada layar lebar, dan di tengah pada layar HP. Jika sebuah judul harus mulai di bawah gambar sebelumnya, tambahkan `{ .clear }` di akhir judul.

- **Kotak catatan**: gunakan `!!! note`, `!!! tip`, `!!! warning`, atau `??? question` untuk kotak yang bisa dibuka-tutup. Lihat [dokumentasi admonition](https://squidfunk.github.io/mkdocs-material/reference/admonitions/).

Screenshot diambil dari aplikasi versi web (Expo) dengan akun contoh *Alya Putri*, supaya nama dan data di semua gambar seragam.

## Menerbitkan ke GitHub Pages

**Cara 1: otomatis lewat GitHub Actions.** Push folder ini ke repositori GitHub, lalu buka **Settings → Pages → Source** dan pilih **GitHub Actions**. Workflow `.github/workflows/deploy.yml` akan membangun dan menerbitkan situs setiap ada push ke branch `main`.

**Cara 2: manual dari laptop.**

```powershell
mkdocs gh-deploy
```

Perintah ini membangun situs dan mendorongnya ke branch `gh-pages`. Setelah itu, pilih branch tersebut di **Settings → Pages**.

Jika situs diterbitkan di subfolder (misalnya `https://username.github.io/maseh-manual/`), tambahkan `site_url` dengan alamat tersebut di `mkdocs.yml`.

## Catatan versi

Material for MkDocs sekarang dalam mode pemeliharaan, dan timnya mengembangkan penerusnya, [Zensical](https://zensical.org/). Zensical bisa membaca `mkdocs.yml` yang sama. MkDocs 2.0 tidak kompatibel dengan tema ini, jadi `requirements.txt` mengunci MkDocs di versi 1.x.
