# Laravel + Vue Dashboard Structure

Arsitektur yang dipakai:

`Yahoo Finance -> extract.py -> PostgreSQL (idx_data) -> Laravel API -> Vue.js Dashboard`

## Kenapa Struktur Ini Cocok

- `extract.py` tetap fokus sebagai ingestion pipeline
- PostgreSQL `idx_data` tetap menjadi source of truth
- Laravel menangani API, auth, dan query bisnis
- Vue.js menangani tampilan dashboard dan chart

Struktur ini lebih cocok daripada tool BI jika kamu ingin dashboard yang benar-benar terasa seperti aplikasi buatan sendiri.

## Layer Arsitektur

### 1. Ingestion Layer

Komponen:
- `extract.py`

Tugas:
- mengambil data dari Yahoo Finance
- menyimpan data ke PostgreSQL `idx_data`

Tabel utama:
- `stock_prices`
- `stock_info`
- `financials`
- `portofolio`

### 2. Reporting Layer di PostgreSQL

File SQL:
- `reporting_views.sql`

View yang disarankan:
- `vw_latest_price`
- `vw_stock_summary`
- `vw_financial_latest`
- `vw_portfolio_performance`

Tujuan:
- menyederhanakan query untuk frontend
- mengurangi logic SQL rumit di Laravel controller
- membuat endpoint API lebih bersih

### 3. Backend Layer

Framework:
- Laravel

Peran Laravel:
- koneksi ke PostgreSQL `idx_data`
- menyediakan endpoint JSON untuk frontend
- optional: auth, role, dan filter request

Struktur backend yang disarankan:

```text
laravel-app/
├── app/
│   ├── Http/Controllers/Api/
│   │   ├── StockController.php
│   │   └── PortfolioController.php
│   ├── Models/
│   │   ├── StockPrice.php
│   │   ├── StockInfo.php
│   │   ├── Financial.php
│   │   └── Portfolio.php
│   └── Services/
│       └── DashboardService.php
├── routes/
│   └── api.php
└── config/
    └── database.php
```

Endpoint API yang disarankan:

- `GET /api/stocks/prices`
  - data tren harga
- `GET /api/stocks/summary`
  - data ringkasan saham dari `vw_stock_summary`
- `GET /api/stocks/financials`
  - data fundamental dari `vw_financial_latest`
- `GET /api/portfolio/performance`
  - data performa portofolio dari `vw_portfolio_performance`

Contoh parameter:

- `/api/stocks/prices?ticker=BBCA`
- `/api/stocks/financials?ticker=TLKM`

## Frontend Layer

Framework:
- Vue.js

Chart library yang cocok:
- `Chart.js` via `vue-chartjs`
- atau `ApexCharts`

Struktur frontend yang disarankan:

```text
vue-app/
├── src/
│   ├── views/
│   │   ├── OverviewView.vue
│   │   ├── FundamentalView.vue
│   │   └── PortfolioView.vue
│   ├── components/
│   │   ├── PriceTrendChart.vue
│   │   ├── LatestPriceBarChart.vue
│   │   ├── FinancialTable.vue
│   │   ├── PortfolioPnlChart.vue
│   │   └── SummaryCards.vue
│   ├── services/
│   │   └── api.js
│   └── router/
│       └── index.js
```

Peran frontend:
- memanggil endpoint Laravel
- menampilkan chart
- menyediakan filter ticker dan tanggal
- menyusun layout dashboard

## Struktur Dashboard

### 1. Overview

Komponen:
- summary cards
- line chart harga saham
- bar chart harga terakhir per ticker
- tabel ringkasan saham

Data source:
- `stock_prices`
- `vw_stock_summary`

### 2. Fundamental

Komponen:
- info emiten
- tabel metric finansial terbaru
- chart financial metrics

Data source:
- `stock_info`
- `vw_financial_latest`

### 3. Portofolio

Komponen:
- KPI total modal
- KPI nilai pasar
- KPI unrealized pnl
- bar chart pnl per ticker
- tabel portofolio

Data source:
- `vw_portfolio_performance`

## Alur Data

Alur request yang ideal:

1. `extract.py` mengisi PostgreSQL `idx_data`
2. Laravel membaca tabel atau view reporting
3. Laravel mengembalikan JSON
4. Vue.js mengambil JSON via axios/fetch
5. Chart Vue merender data

Contoh:

```text
Vue PriceTrendChart -> GET /api/stocks/prices?ticker=BBCA
Laravel StockController -> query stock_prices
PostgreSQL -> return rows
Laravel -> JSON response
Vue -> render line chart
```

## Rekomendasi Implementasi

Kalau mau rapi dan scalable:

- gunakan `reporting_views.sql` untuk query yang sering dipakai dashboard
- gunakan Laravel API Resource atau Transformer untuk response JSON
- gunakan service layer di Laravel jika logic mulai bertambah
- frontend Vue fokus di rendering, jangan menaruh SQL atau logic bisnis berat

## Kesimpulan

Struktur terbaik untuk project ini jika memakai Laravel + Vue.js adalah:

- PostgreSQL `idx_data` sebagai database utama
- view reporting di database untuk menyederhanakan data dashboard
- Laravel sebagai API layer
- Vue.js sebagai presentation layer

Jadi bukan:
- frontend langsung ke database

Tetapi:
- database -> Laravel API -> Vue.js

Ini adalah pola yang paling bersih untuk tugas data engineering yang berkembang menjadi dashboard aplikasi.
