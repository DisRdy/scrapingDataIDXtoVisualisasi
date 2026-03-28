<template>
  <div class="grid">
    <header class="page-header">
      <div>
        <h2>Fundamental</h2>
        <p>Profil emiten dan metric finansial terbaru.</p>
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

    <section class="panel">
      <h3>Profil Emiten</h3>
      <div class="grid grid-3">
        <div class="metric-card">
          <span>Ticker</span>
          <strong>{{ selectedRow.ticker || '-' }}</strong>
        </div>
        <div class="metric-card">
          <span>Sector</span>
          <strong>{{ selectedRow.sector || '-' }}</strong>
        </div>
        <div class="metric-card">
          <span>Industry</span>
          <strong>{{ selectedRow.industry || '-' }}</strong>
        </div>
      </div>
      <p style="margin-top: 16px">{{ selectedRow.long_name || '-' }}</p>
    </section>

    <FinancialTable :rows="financialRows" />
  </div>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import FinancialTable from '../components/FinancialTable.vue'
import { fetchFinancials, fetchStockSummary } from '../services/api'

const summaryRows = ref([])
const financialRows = ref([])
const selectedTicker = ref('')

const loadSummary = async () => {
  summaryRows.value = await fetchStockSummary()
  if (!selectedTicker.value && summaryRows.value.length) {
    selectedTicker.value = summaryRows.value[0].ticker
  }
}

const loadFinancials = async () => {
  if (!selectedTicker.value) return
  financialRows.value = await fetchFinancials(selectedTicker.value)
}

onMounted(async () => {
  await loadSummary()
  await loadFinancials()
})

watch(selectedTicker, loadFinancials)

const selectedRow = computed(() =>
  summaryRows.value.find((row) => row.ticker === selectedTicker.value) ?? {}
)
</script>
