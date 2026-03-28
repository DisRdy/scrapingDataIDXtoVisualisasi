<template>
  <div class="grid">
    <header class="page-header">
      <div>
        <h2>Portofolio</h2>
        <p>Nilai pasar dan unrealized PnL portofolio saat ini.</p>
      </div>
    </header>

    <SummaryCards :metrics="metrics" />

    <PortfolioPnlChart :rows="portfolioRows" />

    <section class="panel">
      <h3>Detail Portofolio</h3>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Ticker</th>
              <th>Lot</th>
              <th>Harga Beli</th>
              <th>Latest Close</th>
              <th>Total Modal</th>
              <th>Nilai Pasar</th>
              <th>Unrealized PnL</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in portfolioRows" :key="row.id">
              <td>{{ row.ticker }}</td>
              <td>{{ Number(row.lot).toLocaleString() }}</td>
              <td>{{ Number(row.harga_beli).toLocaleString() }}</td>
              <td>{{ Number(row.latest_close ?? 0).toLocaleString() }}</td>
              <td>{{ Number(row.total_modal).toLocaleString() }}</td>
              <td>{{ Number(row.nilai_pasar).toLocaleString() }}</td>
              <td>{{ Number(row.unrealized_pnl).toLocaleString() }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import PortfolioPnlChart from '../components/PortfolioPnlChart.vue'
import SummaryCards from '../components/SummaryCards.vue'
import { fetchPortfolioPerformance } from '../services/api'

const portfolioRows = ref([])

onMounted(async () => {
  portfolioRows.value = await fetchPortfolioPerformance()
})

const metrics = computed(() => {
  const totalModal = portfolioRows.value.reduce((sum, row) => sum + Number(row.total_modal ?? 0), 0)
  const nilaiPasar = portfolioRows.value.reduce((sum, row) => sum + Number(row.nilai_pasar ?? 0), 0)
  const unrealizedPnl = portfolioRows.value.reduce((sum, row) => sum + Number(row.unrealized_pnl ?? 0), 0)

  return [
    { label: 'Total Modal', value: totalModal.toLocaleString() },
    { label: 'Nilai Pasar', value: nilaiPasar.toLocaleString() },
    { label: 'Unrealized PnL', value: unrealizedPnl.toLocaleString() },
  ]
})
</script>
