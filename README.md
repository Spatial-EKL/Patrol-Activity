# Peta Patroli PT EKL (hosting statis)

Isi paket:
- `index.html`: halaman peta (peta dasar OSM/Satelit/Topografi, filter Tahun, Tahun RC, Bulan, Unit).
- `data/petak.json`: poligon petak dan areal kerja (jarang berubah).
- `data/tracks.json`: jalur tracking patroli (diperbarui manual dengan `update_tracks.py`).
- `update_tracks.py`: skrip untuk menambah tracking baru dari zip shapefile.

Titik temuan, petak yang dikunjungi, dan jumlah patroli dibaca **langsung dari Spreadsheet rekap** setiap halaman dibuka (dan tiap 10 menit). Jadi tidak perlu upload ulang saat ada isian baru.

## 1. Izinkan Spreadsheet dibaca peta
Buka file "Rekap Temuan Patroli PT EKL" → Bagikan → Akses umum → **Siapa saja yang memiliki link: Pelihat**.
Jangan hapus atau ganti nama sheet `db.Form1` sampai `db.Form6`.
PERHATIAN: dengan cara ini isi sheet (termasuk koordinat temuan satwa dan nama personil) bisa dibaca siapa saja yang tahu link-nya. Jangan sebarkan link peta ke luar tim bila datanya sensitif.

## 2. Pasang di GitHub Pages (gratis)
1. Buat akun di github.com lalu klik **New repository**. Beri nama, misalnya `peta-patroli-ekl`, pilih Public, Create.
2. Klik **uploading an existing file**, tarik semua isi folder ini (termasuk folder `data`), lalu **Commit changes**.
3. Buka **Settings → Pages**. Pada Source pilih **Deploy from a branch**, branch `main`, folder `/ (root)`, Save.
4. Tunggu 1 sampai 2 menit. Alamat peta: `https://NAMA-AKUN.github.io/peta-patroli-ekl/`

Alternatif tanpa GitHub: tarik folder ini ke https://app.netlify.com/drop (buat akun gratis agar alamatnya permanen).

## 3. Menambah tracking baru
1. Pasang Python 3, lalu: `pip install pyshp shapely numpy pyproj`
2. Letakkan zip tracking baru di folder ini, jalankan: `python update_tracks.py Tracking_Y4.zip`
3. Upload ulang `data/tracks.json` ke GitHub (Add file → Upload files, timpa yang lama).
Skrip membuang data sebelum Jan 2025 dan mengabaikan jalur yang sudah ada, jadi aman dijalankan berulang.

## 4. Mengganti sumber Spreadsheet
Ubah `SHEET_ID` di bagian `CFG` pada `index.html` (ID ada di link Spreadsheet, di antara `/d/` dan `/edit`).
