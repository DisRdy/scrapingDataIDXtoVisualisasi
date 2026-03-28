<template>
  <div class="grid">
    <header class="page-header">
      <div>
        <h2>Overview</h2>
        <p>Ringkasan tren harga dan performa saham IDX.</p>
      </div>

      <div class="toolbar">
        <label for="ticker">Ticker</label>
        <select id="ticker" v-model="selectedTicker">
          <option v-for="row in summaryRows" :key="row.ticker" :value="row.ticker">
            {{ row.ticker }}
          </option>
        </select>
      </div>
    </header>

    <SummaryCards :metrics="metrics" />

    <div class="grid grid-2">
      <PriceTrendChart :rows="priceRows" />
      <LatestPriceBarChart :rows="summaryRows" />
    </div>

    <section class="panel">
      <h3>Ringkasan Saham</h3>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Ticker</th>
              <th>Nama</th>
              <th>Sector</th>
              <th>Latest Close</th>
              <th>Volume</th>
              <th>PE Ratio</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in summaryRows" :key="row.ticker">
              <td>{{ row.ticker }}</td>
              <td>{{ row.long_name }}</td>
              <td>{{ row.sector }}</td>
              <td>{{ Number(row.latest_close).toLocaleString() }}</td>
              <td>{{ Number(row.latest_volume).toLocaleString() }}</td>
              <td>{{ Number(row.pe_ratio ?? 0).toLocaleString() }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import LatestPriceBarChart from '../components/LatestPriceBarChart.vue'
import PriceTrendChart from '../components/PriceTrendChart.vue'
import SummaryCards from '../components/SummaryCards.vue'
import { fetchStockPrices, fetchStockSummary } from '../services/api'

const summaryRows = ref([])
const priceRows = ref([])
const selectedTicker = ref('')

const loadSummary = async () => {
  summaryRows.value = await fetchStockSummary()
  if (!selectedTicker.value && summaryRows.value.length) {
    selectedTicker.value = summaryRows.value[0].ticker
  }
}

const loadPrices = async () => {
  if (!selectedTicker.value) return
  priceRows.value = await fetchStockPrices(selectedTicker.value)
}

onMounted(async () => {
  await loadSummary()
  await loadPrices()
})

watch(selectedTicker, loadPrices)

const selectedRow = computed(() =>
  summaryRows.value.find((row) => row.ticker === selectedTicker.value) ?? {}
)

const metrics = computed(() => [
  { label: 'Latest Close', value: Number(selectedRow.value.latest_close ?? 0).toLocaleString() },
  { label: 'Latest Volume', value: Number(selectedRow.value.latest_volume ?? 0).toLocaleString() },
  { label: 'Market Cap', value: Number(selectedRow.value.market_cap ?? 0).toLocaleString() },
])
</script>
