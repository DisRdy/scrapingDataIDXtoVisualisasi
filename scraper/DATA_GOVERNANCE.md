# Data Governance `idx_data`

Dokumen ini merangkum implementasi standar data governance sederhana pada project scraper saham IDX.

## 1. Klasifikasi Data

Kategori data pada project ini:

- Public financial data
  - `stock_prices`
  - `stock_info`
  - `financials`
- Internal usage data
  - `portofolio`
- Sensitive operational data
  - credential database seperti `DB_USER` dan `DB_PASS`

Kesimpulan:
- Dataset utama scraper tidak mengandung data pribadi atau PII.
- Area sensitif utama pada project ini adalah kredensial koneksi database.

## 2. Implementasi Masking

Masking diterapkan pada informasi sensitif operasional, yaitu:

- `DB_USER`
- `DB_PASS`

Implementasi:
- Saat runtime configuration ditampilkan, nilai user dan password tidak ditampilkan utuh.
- Fungsi masking ada di `extract.py` melalui helper `mask_secret()`.

Contoh hasil masking:

```text
user=de***r
pass=de*******3
```

Tujuan:
- Mencegah credential tampil secara penuh pada log terminal
- Menjaga praktik keamanan dasar pada pipeline

## 3. Data Quality dan Filtering yang Sudah Diterapkan

Filtering:
- Mengambil hanya ticker yang ada pada watchlist
- Mengambil histori harga hanya untuk periode `3mo`
- Mengambil field yang relevan saja dari hasil extract

Quality check dasar:
- Validasi dataframe tidak kosong sebelum load
- Standardisasi ticker dengan menghapus suffix `.JK`
- Rename kolom agar konsisten
- Konversi tipe tanggal
- Pencegahan duplikasi memakai `UNIQUE` dan `ON CONFLICT`

## 4. Data Dictionary

Data dictionary formal tersedia di file:

- `DATA_DICTIONARY.md`

Isi utama data dictionary:
- nama tabel
- deskripsi tabel
- grain data
- daftar kolom
- tipe data
- nullable
- aturan key

## 5. Rekomendasi Governance Lanjutan

Standar yang masih bisa ditambahkan:

- Validasi nilai null untuk field penting seperti `ticker`, `date`, `close`
- Validasi nilai anomali seperti `high < low` atau `volume < 0`
- Pemisahan database metadata Airflow dan database data bisnis
- Penyimpanan credential melalui `.env` atau secret manager, tanpa default credential yang mudah ditebak
- Penambahan owner dataset, refresh frequency, dan source URL pada data dictionary
