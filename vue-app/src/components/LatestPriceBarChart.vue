<template>
  <div class="panel">
    <h3>Harga Terakhir per Ticker</h3>
    <div v-if="chartData.labels.length" class="chart-frame chart-frame-bar">
      <Bar :data="chartData" :options="options" />
    </div>
    <p v-else class="muted">Belum ada data ringkasan saham.</p>
  </div>
</template>

<script setup>
import {
  BarElement,
  CategoryScale,
  Chart as ChartJS,
  Legend,
  LinearScale,
  Tooltip,
} from 'chart.js'
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend)

const props = defineProps({
  rows: {
    type: Array,
    default: () => [],
  },
})

const chartData = computed(() => ({
  labels: props.rows.map((row) => row.ticker),
  datasets: [
    {
      label: 'Latest Close',
      data: props.rows.map((row) => Number(row.latest_close)),
      backgroundColor: ['#38bdf8', '#22c55e', '#f59e0b', '#ef4444', '#a855f7', '#14b8a6'],
      borderRadius: 8,
      borderSkipped: false,
      maxBarThickness: 48,
      categoryPercentage: 0.72,
      barPercentage: 0.9,
    },
  ],
}))

const options = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false,
    },
    tooltip: {
      callbacks: {
        label: (context) => `Close: ${Number(context.raw).toLocaleString()}`,
      },
    },
  },
  scales: {
    x: {
      ticks: {
        color: '#94a3b8',
        maxRotation: 0,
      },
      grid: { display: false },
    },
    y: {
      ticks: { color: '#94a3b8' },
      grid: { color: 'rgba(148, 163, 184, 0.1)' },
      beginAtZero: true,
    },
  },
}
</script>
