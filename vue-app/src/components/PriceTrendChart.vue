<template>
  <div class="panel">
    <h3>Tren Harga Penutupan</h3>
    <div v-if="chartData.labels.length" class="chart-frame">
      <Line :data="chartData" :options="options" />
    </div>
    <p v-else class="muted">Belum ada data harga untuk ticker ini.</p>
  </div>
</template>

<script setup>
import {
  CategoryScale,
  Chart as ChartJS,
  Legend,
  LineElement,
  LinearScale,
  PointElement,
  Tooltip,
} from 'chart.js'
import { computed } from 'vue'
import { Line } from 'vue-chartjs'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend)

const props = defineProps({
  rows: {
    type: Array,
    default: () => [],
  },
})

const chartData = computed(() => ({
  labels: props.rows.map((row) => row.date),
  datasets: [
    {
      label: 'Close Price',
      data: props.rows.map((row) => Number(row.close)),
      borderColor: '#38bdf8',
      backgroundColor: 'rgba(56, 189, 248, 0.24)',
      tension: 0.3,
      fill: true,
    },
  ],
}))

const options = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: {
        color: '#e2e8f0',
      },
    },
  },
  scales: {
    x: {
      ticks: { color: '#94a3b8' },
      grid: { color: 'rgba(148, 163, 184, 0.1)' },
    },
    y: {
      ticks: { color: '#94a3b8' },
      grid: { color: 'rgba(148, 163, 184, 0.1)' },
    },
  },
}
</script>
