CREATE OR REPLACE VIEW vw_latest_price AS
SELECT DISTINCT ON (ticker)
    ticker,
    date AS price_date,
    close AS latest_close,
    volume AS latest_volume
FROM stock_prices
ORDER BY ticker, date DESC;


CREATE OR REPLACE VIEW vw_stock_summary AS
SELECT
    si.ticker,
    si.long_name,
    si.sector,
    si.industry,
    si.market_cap,
    si.pe_ratio,
    lp.price_date,
    lp.latest_close,
    lp.latest_volume
FROM stock_info si
LEFT JOIN vw_latest_price lp
    ON si.ticker = lp.ticker;


CREATE OR REPLACE VIEW vw_financial_latest AS
WITH latest_period AS (
    SELECT
        ticker,
        MAX(period) AS latest_period
    FROM financials
    GROUP BY ticker
)
SELECT
    f.ticker,
    f.period,
    f.metric,
    f.value
FROM financials f
JOIN latest_period lp
    ON f.ticker = lp.ticker
   AND f.period = lp.latest_period;


CREATE OR REPLACE VIEW vw_portfolio_performance AS
SELECT
    p.id,
    p.ticker,
    p.lot,
    p.harga_beli,
    p.tanggal,
    p.catatan,
    lp.price_date,
    lp.latest_close,
    (p.lot * 100 * p.harga_beli) AS total_modal,
    (p.lot * 100 * COALESCE(lp.latest_close, 0)) AS nilai_pasar,
    ((p.lot * 100 * COALESCE(lp.latest_close, 0)) - (p.lot * 100 * p.harga_beli)) AS unrealized_pnl
FROM portofolio p
LEFT JOIN vw_latest_price lp
    ON p.ticker = lp.ticker;
