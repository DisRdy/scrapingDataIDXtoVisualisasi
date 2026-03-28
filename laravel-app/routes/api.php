<?php

use App\Http\Controllers\Api\PortfolioController;
use App\Http\Controllers\Api\StockController;
use Illuminate\Support\Facades\Route;

Route::prefix('stocks')->group(function (): void {
    Route::get('/prices', [StockController::class, 'prices']);
    Route::get('/summary', [StockController::class, 'summary']);
    Route::get('/financials', [StockController::class, 'financials']);
});

Route::prefix('portfolio')->group(function (): void {
    Route::get('/performance', [PortfolioController::class, 'performance']);
});
