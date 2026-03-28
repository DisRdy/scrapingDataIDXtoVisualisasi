import yfinance as yf
import pandas as pd
from datetime import datetime
from sqlalchemy import create_engine, text
import os
import time

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "idx_data")
DB_USER = os.getenv("DB_USER", "de_user")
DB_PASS = os.getenv("DB_PASS", "de_pass123")

ENGINE = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

WATCHLIST = ["BBCA.JK", "TLKM.JK", "GOTO.JK", "BMRI.JK", "ASII.JK", "BBRI.JK"]


def mask_secret(value: str, visible_prefix: int = 2, visible_suffix: int = 1) -> str:
    if not value:
        return "***"
    if len(value) <= visible_prefix + visible_suffix:
        return "*" * len(value)
    return (
        value[:visible_prefix]
        + "*" * (len(value) - visible_prefix - visible_suffix)
        + value[-visible_suffix:]
    )


def print_runtime_config():
    print(
        "🔐 Konfigurasi DB "
        f"host={DB_HOST} port={DB_PORT} db={DB_NAME} "
        f"user={mask_secret(DB_USER)} pass={mask_secret(DB_PASS)}"
    )


def init_tables():
    with ENGINE.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS stock_prices (
                id           SERIAL PRIMARY KEY,
                ticker       VARCHAR(20),
                date         DATE,
                open         NUMERIC,
                high         NUMERIC,
                low          NUMERIC,
                close        NUMERIC,
                volume       BIGINT,
                extracted_at TIMESTAMP DEFAULT NOW(),
                UNIQUE(ticker, date)
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS stock_info (
                id           SERIAL PRIMARY KEY,
                ticker       VARCHAR(20),
                long_name    TEXT,
                sector       TEXT,
                industry     TEXT,
                market_cap   BIGINT,
                pe_ratio     NUMERIC,
                extracted_at TIMESTAMP DEFAULT NOW(),
                UNIQUE(ticker)
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS financials (
                id           SERIAL PRIMARY KEY,
                ticker       VARCHAR(20),
                period       DATE,
                metric       TEXT,
                value        NUMERIC,
                extracted_at TIMESTAMP DEFAULT NOW(),
                UNIQUE(ticker, period, metric)
            );
        """))
        conn.commit()
    print("✅ Tabel siap")


def extract_stock_price(ticker: str) -> pd.DataFrame:
    stock = yf.Ticker(ticker)
    df = stock.history(period="3mo")
    if df.empty:
        raise ValueError(f"Tidak ada data untuk {ticker}")
    df = df.reset_index()
    df["ticker"] = ticker.replace(".JK", "")
    df["extracted_at"] = datetime.now()
    df = df.rename(columns={
        "Date": "date", "Open": "open", "High": "high",
        "Low": "low", "Close": "close", "Volume": "volume",
    })
    return df[["ticker", "date", "open", "high", "low", "close", "volume", "extracted_at"]]


def extract_stock_info(ticker: str) -> dict:
    info = yf.Ticker(ticker).info
    return {
        "ticker"      : ticker.replace(".JK", ""),
        "long_name"   : info.get("longName"),
        "sector"      : info.get("sector"),
        "industry"    : info.get("industry"),
        "market_cap"  : info.get("marketCap"),
        "pe_ratio"    : info.get("trailingPE"),
        "extracted_at": datetime.now(),
    }


def extract_financials(ticker: str) -> pd.DataFrame:
    df_raw = yf.Ticker(ticker).income_stmt
    if df_raw is None or df_raw.empty:
        raise ValueError(f"Tidak ada data finansial untuk {ticker}")
    records = []
    for period in df_raw.columns:
        for metric in df_raw.index:
            val = df_raw.loc[metric, period]
            records.append({
                "ticker"      : ticker.replace(".JK", ""),
                "period"      : period.date() if hasattr(period, "date") else period,
                "metric"      : str(metric),
                "value"       : float(val) if pd.notna(val) else None,
                "extracted_at": datetime.now(),
            })
    return pd.DataFrame(records)


def load_stock_prices(df: pd.DataFrame):
    df["date"] = pd.to_datetime(df["date"]).dt.date
    inserted = 0
    with ENGINE.connect() as conn:
        for _, row in df.iterrows():
            result = conn.execute(text("""
                INSERT INTO stock_prices
                    (ticker, date, open, high, low, close, volume, extracted_at)
                VALUES
                    (:ticker, :date, :open, :high, :low, :close, :volume, :extracted_at)
                ON CONFLICT (ticker, date) DO NOTHING
            """), row.to_dict())
            inserted += result.rowcount
        conn.commit()
    print(f"  💾 {inserted} baru, {len(df)-inserted} skip duplikat → stock_prices")


def load_stock_info(info: dict):
    with ENGINE.connect() as conn:
        conn.execute(text("""
            INSERT INTO stock_info
                (ticker, long_name, sector, industry, market_cap, pe_ratio, extracted_at)
            VALUES
                (:ticker, :long_name, :sector, :industry, :market_cap, :pe_ratio, :extracted_at)
            ON CONFLICT (ticker) DO UPDATE SET
                market_cap   = EXCLUDED.market_cap,
                pe_ratio     = EXCLUDED.pe_ratio,
                extracted_at = EXCLUDED.extracted_at
        """), info)
        conn.commit()
    print(f"  💾 Upsert {info['ticker']} → stock_info")


def load_financials(df: pd.DataFrame):
    inserted = 0
    with ENGINE.connect() as conn:
        for _, row in df.iterrows():
            result = conn.execute(text("""
                INSERT INTO financials
                    (ticker, period, metric, value, extracted_at)
                VALUES
                    (:ticker, :period, :metric, :value, :extracted_at)
                ON CONFLICT (ticker, period, metric) DO NOTHING
            """), row.to_dict())
            inserted += result.rowcount
        conn.commit()
    print(f"  💾 {inserted} baru, {len(df)-inserted} skip duplikat → financials")


def run():
    print("=" * 50)
    print(f"🏦 IDX Scraper — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    init_tables()

    for ticker in WATCHLIST:
        print(f"\n📥 {ticker}...")
        try:
            load_stock_prices(extract_stock_price(ticker))
        except Exception as e:
            print(f"  ❌ Harga: {e}")
        try:
            load_stock_info(extract_stock_info(ticker))
        except Exception as e:
            print(f"  ❌ Info: {e}")
        try:
            load_financials(extract_financials(ticker))
        except Exception as e:
            print(f"  ❌ Finansial: {e}")
        time.sleep(2)

    print("\n✅ Pipeline selesai!")


if __name__ == "__main__":
    print("⏳ Menunggu PostgreSQL siap...")
    time.sleep(10)
    print_runtime_config()
    run()
