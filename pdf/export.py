"""
Ekspor PDF panduan pengguna MASEH.

Hook MkDocs ini menggabungkan semua halaman di bagian Panduan menjadi satu PDF
setiap kali situs dibangun dengan `mkdocs build`. Hasilnya ikut terbit bersama
situs di `extra.pdf.file` (bawaan: unduh/panduan-pengguna-maseh.pdf).

Alurnya:
1. Plugin print-site menyusun halaman-halaman menjadi satu halaman cetak.
   Hook ini membatasi isinya ke bagian navigasi Panduan saja.
2. Setelah situs selesai dibangun, halaman cetak dibuka di Chrome lewat
   Playwright, diberi gaya dari pdf/pdf.css, lalu dicetak ke PDF.
3. Bookmark PDF hasil cetakan pertama dipakai untuk mengisi nomor halaman
   di daftar isi, lalu halaman dicetak ulang.

Saat `mkdocs serve`, PDF dicetak sekali ketika serve dimulai, lalu dipakai ulang
setiap kali situs dimuat ulang agar tetap cepat. Isinya baru diperbarui setelah
serve dijalankan ulang.

Variabel lingkungan MASEH_PDF:
- tidak diisi: seperti di atas
- 1: PDF dicetak ulang setiap kali situs dibangun, termasuk setiap muat ulang serve
- 0: PDF tidak dibuat
"""

from __future__ import annotations

import contextlib
import datetime
import functools
import http.server
import io
import logging
import os
import threading
import time
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.plugins import event_priority
from mkdocs.structure.nav import Navigation, Section

log = logging.getLogger("mkdocs.hooks.pdf")

HERE = Path(__file__).resolve().parent
PDF_CSS = HERE / "pdf.css"

BULAN = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]

DEFAULTS = {
    "file": "unduh/panduan-pengguna-maseh.pdf",
    "section": "panduan/",
    "title": "Panduan Pengguna MASEH",
    "version": "",
}

# MkDocs memuat hook sekali per proses, jadi isi _state bertahan antar-muat ulang serve.
_state: dict = {"command": None, "nav": None, "pdf": None}


def on_startup(command, dirty):
    _state["command"] = command


def on_config(config):
    pdf = {**DEFAULTS, **(config.extra.get("pdf") or {})}
    today = datetime.date.today()
    pdf["date"] = f"{today.day} {BULAN[today.month - 1]} {today.year}"
    config.extra["pdf"] = pdf

    if "print-site" not in config.plugins:
        raise PluginError("[pdf] Plugin 'print-site' belum diaktifkan di mkdocs.yml.")
    return config


# Dijalankan setelah print-site mencatat urutan navigasi, supaya pilihan di sini yang dipakai.
@event_priority(-100)
def on_nav(nav: Navigation, config, files):
    prefix = config.extra["pdf"]["section"]
    section = _find_section(nav.items, prefix)
    if section is None:
        raise PluginError(f"[pdf] Tidak ada bagian navigasi yang berisi halaman '{prefix}…'.")

    # Isi PDF = anak-anak bagian Panduan, jadi bab langsung bernomor 1, 2, 3, …
    config.plugins["print-site"].renderer.items = section.children
    _state["nav"] = nav
    return nav


def _find_section(items, prefix):
    for item in items:
        if isinstance(item, Section):
            if any(c.is_page and c.file.src_uri.startswith(prefix) for c in item.children):
                return item
            found = _find_section(item.children, prefix)
            if found:
                return found
    return None


def _mode() -> str:
    """'fresh' = cetak PDF baru, 'reuse' = pakai PDF dari awal serve, 'off' = lewati."""
    flag = os.environ.get("MASEH_PDF", "").strip()
    if flag == "0":
        return "off"
    if flag == "1" or _state["command"] in ("build", "gh-deploy"):
        return "fresh"
    # mkdocs serve: cetak sekali saat mulai, lalu pakai ulang agar muat ulang tetap cepat
    return "reuse" if _state["pdf"] else "fresh"


# Dijalankan setelah print-site selesai menulis halaman cetak.
@event_priority(-100)
def on_post_build(config):
    mode = _mode()
    if mode == "off":
        log.info("[pdf] Ekspor PDF dilewati (MASEH_PDF=0).")
        return

    pdf = config.extra["pdf"]
    site_dir = Path(config.site_dir)
    out = site_dir / pdf["file"]
    out.parent.mkdir(parents=True, exist_ok=True)

    if mode == "reuse":
        out.write_bytes(_state["pdf"])
        log.info("[pdf] Memakai PDF yang dicetak saat serve dimulai.")
        return

    serving = _state["command"] not in ("build", "gh-deploy")
    print_url = config.plugins["print-site"].print_file.url
    started = time.perf_counter()
    try:
        with _serve(site_dir) as base:
            data, pages = _render(base, print_url, config)
    except PluginError as exc:
        if not serving:
            raise
        # Saat serve, situs tetap dijalankan walaupun PDF gagal dibuat.
        log.warning(f"{exc}\n[pdf] Situs tetap berjalan, tetapi tombol unduh PDF belum berfungsi.")
        return

    out.write_bytes(data)
    _state["pdf"] = data
    note = " PDF ini dipakai ulang selama serve berjalan." if serving else ""
    log.info(
        f"[pdf] {out.relative_to(site_dir).as_posix()} dibuat "
        f"({pages} halaman, {time.perf_counter() - started:.1f} detik).{note}"
    )


@contextlib.contextmanager
def _serve(root: Path):
    """Menyajikan folder situs lewat HTTP lokal agar halaman dimuat seperti di web."""

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    httpd = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(root))
    )
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_port}"
    finally:
        httpd.shutdown()
        httpd.server_close()


def _launch(playwright):
    """Memakai Google Chrome yang terpasang; jika tidak ada, Chromium bawaan Playwright."""
    errors = []
    for options in ({"channel": "chrome"}, {}):
        try:
            return playwright.chromium.launch(**options)
        except Exception as exc:  # noqa: BLE001 - coba pilihan berikutnya
            errors.append(str(exc).splitlines()[0])
    raise PluginError(
        "[pdf] Browser untuk mencetak PDF tidak ditemukan. Pasang Google Chrome, atau jalankan "
        "`python -m playwright install chromium`. Set MASEH_PDF=0 untuk melewati ekspor PDF.\n"
        + "\n".join(errors)
    )


def _render(base: str, print_url: str, config) -> tuple[bytes, int]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise PluginError(
            "[pdf] Playwright belum terpasang. Jalankan `pip install -r requirements.txt`."
        ) from exc

    pdf = config.extra["pdf"]
    footer = pdf["title"].replace("\\", "\\\\").replace('"', '\\"')
    css = PDF_CSS.read_text(encoding="utf-8")
    css += f'\n@page {{ @bottom-left {{ content: "{footer}"; }} }}\n@page :first {{ @bottom-left {{ content: none; }} }}\n'

    with sync_playwright() as p:
        browser = _launch(p)
        try:
            page = browser.new_page(color_scheme="light", locale="id-ID")
            url = f"{base}/{print_url}"
            response = page.goto(url, wait_until="networkidle")
            if response is None or not response.ok:
                raise PluginError(f"[pdf] Halaman cetak tidak bisa dibuka: {url}")
            page.add_style_tag(content=css)
            page.evaluate(PREPARE_JS, {
                "title": pdf["title"],
                "siteUrl": config.site_url or "",
                "pageUrls": _page_urls(),
                "printPath": print_url,
            })

            _check_width(page)

            options = dict(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
            first = page.pdf(**options)
            numbers = _chapter_pages(first)
            filled = page.evaluate(FILL_TOC_JS, numbers)
            if not filled:
                log.warning("[pdf] Nomor halaman daftar isi tidak bisa dicocokkan dengan bookmark PDF.")
                return first, _count_pages(first)
            final = page.pdf(**options)
            return final, _count_pages(final)
        finally:
            browser.close()


# Lebar area isi A4 dalam px CSS: 210 mm dikurangi margin kiri-kanan 17 mm di pdf.css.
CONTENT_WIDTH_PX = round((210 - 2 * 17) / 25.4 * 96)


def _check_width(page):
    """Memperingatkan jika ada isi yang lebih lebar dari kertas.

    Jika itu terjadi, Chrome mengecilkan seluruh isi PDF agar muat, sehingga teks jadi
    kecil dan gambar bisa terpotong di tepi kanan.
    """
    page.set_viewport_size({"width": CONTENT_WIDTH_PX, "height": 1000})
    page.emulate_media(media="print")
    wide = page.evaluate(WIDE_ELEMENTS_JS, CONTENT_WIDTH_PX)
    if wide:
        log.warning(
            "[pdf] Ada isi yang lebih lebar dari kertas, sehingga Chrome mengecilkan seluruh PDF: "
            + ", ".join(wide)
        )


def _page_urls() -> dict:
    """Kunci anchor print-site untuk setiap halaman → URL halaman itu di situs."""
    from mkdocs_print_site_plugin.urls import get_page_key

    nav = _state["nav"]
    return {get_page_key(p.url): p.url for p in nav.pages} if nav else {}


def _outline_items(pdf_bytes: bytes):
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(pdf_bytes))
    return reader, [o for o in reader.outline if not isinstance(o, list)]


def _chapter_pages(pdf_bytes: bytes) -> list[dict]:
    """Judul dan nomor halaman setiap bookmark tingkat atas (bab), sesuai urutan."""
    reader, items = _outline_items(pdf_bytes)
    return [{"title": o.title, "page": reader.get_destination_page_number(o) + 1} for o in items]


def _count_pages(pdf_bytes: bytes) -> int:
    from pypdf import PdfReader

    return len(PdfReader(io.BytesIO(pdf_bytes)).pages)


# Menyiapkan halaman cetak sebelum dicetak.
PREPARE_JS = """
async ({ title, siteUrl, pageUrls, printPath }) => {
  document.title = title;

  // Blok lipat (FAQ, catatan) dibuka supaya isinya ikut tercetak.
  document.querySelectorAll('details').forEach((d) => (d.open = true));

  // Rapikan tautan internal. Material menulis ulang sebagian tautan (misalnya daftar isi)
  // menjadi URL absolut ke server lokal ini, yang tidak berguna di dalam PDF.
  // - tujuan ada di halaman cetak  -> anchor (#…) di dalam PDF
  // - halaman lain di situs        -> site_url jika diisi, jika tidak jadi teks biasa
  const here = location.origin + location.pathname;
  const root = here.slice(0, here.length - printPath.length);
  const site = siteUrl ? siteUrl.replace(/\\/?$/, '/') : '';
  const keys = Object.keys(pageUrls).sort((a, b) => b.length - a.length);
  for (const a of document.querySelectorAll('#print-site-page a[href]')) {
    const url = new URL(a.getAttribute('href'), location.href);
    if (url.origin !== location.origin) continue; // tautan eksternal dibiarkan
    let target = '';
    if (url.origin + url.pathname === here && url.hash) {
      const id = decodeURIComponent(url.hash.slice(1));
      if (document.getElementById(id)) {
        a.setAttribute('href', url.hash);
        continue;
      }
      const key = keys.find((k) => id === k || id.startsWith(k + '-'));
      if (key) {
        const rest = id.slice(key.length + 1);
        target = pageUrls[key] + (rest ? '#' + rest : '');
      }
    } else if (url.href.startsWith(root)) {
      target = url.href.slice(root.length);
    }
    if (site && target) a.href = site + target;
    else a.replaceWith(...a.childNodes);
  }

  // Semua gambar dan font harus sudah termuat sebelum dicetak.
  const images = [...document.images];
  images.forEach((img) => (img.loading = 'eager'));
  await Promise.all(images.map((img) => img.decode().catch(() => {})));
  await document.fonts.ready;
}
"""

# Elemen yang melewati lebar kertas, beserta bab tempatnya.
WIDE_ELEMENTS_JS = """
(width) => {
  // Material memasang overflow-x: hidden di <html>, jadi scrollWidth tidak bisa dipakai.
  const found = new Set();
  for (const el of document.querySelectorAll('#print-site-page *')) {
    const r = el.getBoundingClientRect();
    if (r.width && (r.right > width + 1 || r.left < -1)) {
      const chapter = el.closest('section.print-page');
      const name = el.tagName.toLowerCase() + (el.className ? '.' + [...el.classList].join('.') : '');
      found.add(`${name} (${chapter ? chapter.id : 'sampul'})`);
    }
  }
  return [...found].slice(0, 10);
}
"""

# Menambahkan nomor halaman ke daftar isi. Mengembalikan false jika bookmark tidak cocok.
FILL_TOC_JS = """
(outline) => {
  const clean = (s) => s.replace(/[\\u00b6\\s]+/g, ' ').trim().toLowerCase();
  const links = [...document.querySelectorAll('#print-page-toc a[href^="#"]')];
  let found = 0;
  for (const a of links) {
    const target = document.getElementById(a.getAttribute('href').slice(1));
    const h1 = target && (target.matches('h1') ? target : target.querySelector('h1'));
    if (!h1) continue;
    const text = clean(h1.textContent);
    const hit = outline.find((o) => clean(o.title) === text);
    if (!hit) continue;
    let num = a.querySelector('.toc-page');
    if (!num) {
      num = document.createElement('span');
      num.className = 'toc-page';
      a.appendChild(num);
    }
    num.textContent = hit.page;
    found++;
  }
  return links.length > 0 && found === links.length;
}
"""
