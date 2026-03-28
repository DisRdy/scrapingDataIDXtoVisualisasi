import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
})

export const fetchStockPrices = (ticker) =>
  api.get('/stocks/prices', { params: { ticker } }).then((response) => response.data.data)

export const fetchStockSummary = () =>
  api.get('/stocks/summary').then((response) => response.data.data)

export const fetchFinancials = (ticker) =>
  api.get('/stocks/financials', { params: { ticker } }).then((response) => response.data.data)

export const fetchPortfolioPerformance = () =>
  api.get('/portfolio/performance').then((response) => response.data.data)
