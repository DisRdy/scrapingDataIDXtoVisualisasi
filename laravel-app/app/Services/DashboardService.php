<?php

namespace App\Services;

use Illuminate\Support\Facades\DB;

class DashboardService
{
    public function stockPrices(?string $ticker, ?string $dateFrom, ?string $dateTo)
    {
        $query = DB::table('stock_prices')
            ->select(['ticker', 'date', 'open', 'high', 'low', 'close', 'volume', 'extracted_at'])
            ->orderBy('date');

        if ($ticker) {
            $query->where('ticker', strtoupper($ticker));
        }

        if ($dateFrom) {
            $query->whereDate('date', '>=', $dateFrom);
        }

        if ($dateTo) {
            $query->whereDate('date', '<=', $dateTo);
        }

        return $query->get();
    }

    public function stockSummary(?string $ticker)
    {
        $query = DB::table('vw_stock_summary')
            ->select([
                'ticker',
                'long_name',
                'sector',
                'industry',
                'market_cap',
                'pe_ratio',
                'price_date',
                'latest_close',
                'latest_volume',
            ])
            ->orderBy('ticker');

        if ($ticker) {
            $query->where('ticker', strtoupper($ticker));
        }

        return $query->get();
    }

    public function financialLatest(?string $ticker)
    {
        $query = DB::table('vw_financial_latest')
            ->select(['ticker', 'period', 'metric', 'value'])
            ->orderBy('period', 'desc')
            ->orderBy('metric');

        if ($ticker) {
            $query->where('ticker', strtoupper($ticker));
        }

        return $query->get();
    }

    public function portfolioPerformance()
    {
        return DB::table('vw_portfolio_performance')
            ->select([
                'id',
                'ticker',
                'lot',
                'harga_beli',
                'tanggal',
                'catatan',
                'price_date',
                'latest_close',
                'total_modal',
                'nilai_pasar',
                'unrealized_pnl',
            ])
            ->orderBy('ticker')
            ->get();
    }
}
