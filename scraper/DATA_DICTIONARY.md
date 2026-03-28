# Data Dictionary `idx_data`

Dokumen ini menjelaskan dataset utama yang digunakan pada project scraper saham IDX di database `idx_data`.

## Ringkasan Dataset

Source utama:
- Yahoo Finance melalui library `yfinance`

Database:
- `idx_data`

Tabel utama scraper:
- `stock_prices`
- `stock_info`
- `financials`

Tabel tambahan yang ada di database:
- `portofolio`

Catatan:
- Database `idx_data` juga dipakai oleh Airflow, sehingga terdapat tabel metadata Airflow di luar tabel bisnis di atas.

## Tabel `stock_prices`

Deskripsi:
- Menyimpan data harga saham historis harian untuk ticker yang ada di watchlist.

Grain data:
- Satu baris mewakili satu `ticker` pada satu `date`.

Aturan penting:
- Primary key: `id`
- Unique key: kombinasi `ticker, date`
- Filtering saat extract: hanya ticker watchlist dan periode `3mo`

Kolom:

| Kolom | Tipe Data | Nullable | Deskripsi |
|---|---|---|---|
| id | integer | No | Identifier internal tabel |
| ticker | varchar(20) | Yes | Kode saham tanpa suffix `.JK`, contoh `BBCA` |
| date | date | Yes | Tanggal perdagangan |
| open | numeric | Yes | Harga pembukaan |
| high | numeric | Yes | Harga tertinggi |
| low | numeric | Yes | Harga terendah |
| close | numeric | Yes | Harga penutupan |
| volume | bigint | Yes | Volume transaksi |
| extracted_at | timestamp | Yes | Waktu data diekstrak ke pipeline |

## Tabel `stock_info`

Deskripsi:
- Menyimpan informasi profil emiten untuk setiap ticker pada watchlist.

Grain data:
- Satu baris mewakili satu `ticker`.

Aturan penting:
- Primary key: `id`
- Unique key: `ticker`
- Load memakai mekanisme upsert berdasarkan `ticker`

Kolom:

| Kolom | Tipe Data | Nullable | Deskripsi |
|---|---|---|---|
| id | integer | No | Identifier internal tabel |
| ticker | varchar(20) | Yes | Kode saham tanpa suffix `.JK` |
| long_name | text | Yes | Nama panjang perusahaan |
| sector | text | Yes | Sektor perusahaan |
| industry | text | Yes | Industri perusahaan |
| market_cap | bigint | Yes | Kapitalisasi pasar |
| pe_ratio | numeric | Yes | Rasio price-to-earnings |
| extracted_at | timestamp | Yes | Waktu data diekstrak atau diperbarui |

## Tabel `financials`

Deskripsi:
- Menyimpan data laporan keuangan dalam format long-form per ticker, period, dan metric.

Grain data:
- Satu baris mewakili satu `metric` untuk satu `ticker` pada satu `period`.

Aturan penting:
- Primary key: `id`
- Unique key: kombinasi `ticker, period, metric`
- Data berasal dari `income_stmt` Yahoo Finance

Kolom:

| Kolom | Tipe Data | Nullable | Deskripsi |
|---|---|---|---|
| id | integer | No | Identifier internal tabel |
| ticker | varchar(20) | Yes | Kode saham tanpa suffix `.JK` |
| period | date | Yes | Periode laporan keuangan |
| metric | text | Yes | Nama metrik keuangan |
| value | numeric | Yes | Nilai metrik |
| extracted_at | timestamp | Yes | Waktu data diekstrak |

## Tabel `portofolio`

Deskripsi:
- Tabel tambahan yang sudah ada di database `idx_data` dan berisi catatan portofolio saham.

Catatan:
- Tabel ini ada di database aktif, tetapi tidak dibuat oleh file `extract.py` saat ini.

Kolom:

| Kolom | Tipe Data | Nullable | Deskripsi |
|---|---|---|---|
| id | integer | No | Identifier internal tabel |
| ticker | varchar | No | Kode saham |
| lot | integer | No | Jumlah lot yang dimiliki |
| harga_beli | numeric | No | Harga beli saham |
| tanggal | date | Yes | Tanggal transaksi atau input |
| catatan | text | Yes | Catatan tambahan |

## Snapshot Data Saat Dokumen Dibuat

| Tabel | Jumlah Baris | Rentang Data |
|---|---:|---|
| stock_prices | 348 | 2025-12-17 s.d. 2026-03-17 |
| stock_info | 6 | extracted_at 2026-03-23 |
| financials | 1215 | period 2021-12-31 s.d. 2025-12-31 |
| portofolio | 4 | 2026-03-23 |
