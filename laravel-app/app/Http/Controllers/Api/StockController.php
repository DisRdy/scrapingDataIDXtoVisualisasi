<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Services\DashboardService;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;

class StockController extends Controller
{
    public function __construct(private readonly DashboardService $dashboardService)
    {
    }

    public function prices(Request $request): JsonResponse
    {
        $data = $this->dashboardService->stockPrices(
            ticker: $request->string('ticker')->toString() ?: null,
            dateFrom: $request->string('date_from')->toString() ?: null,
            dateTo: $request->string('date_to')->toString() ?: null,
        );

        return response()->json(['data' => $data]);
    }

    public function summary(Request $request): JsonResponse
    {
        $data = $this->dashboardService->stockSummary(
            ticker: $request->string('ticker')->toString() ?: null,
        );

        return response()->json(['data' => $data]);
    }

    public function financials(Request $request): JsonResponse
    {
        $data = $this->dashboardService->financialLatest(
            ticker: $request->string('ticker')->toString() ?: null,
        );

        return response()->json(['data' => $data]);
    }
}
