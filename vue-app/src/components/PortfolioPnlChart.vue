<template>
  <div class="panel">
    <h3>Unrealized PnL Portofolio</h3>
    <div v-if="chartData.labels.length" class="chart-frame chart-frame-bar">
      <Bar :data="chartData" :options="options" />
    </div>
    <p v-else class="muted">Belum ada data portofolio.</p>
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
      label: 'Unrealized PnL',
      data: props.rows.map((row) => Number(row.unrealized_pnl)),
      backgroundColor: props.rows.map((row) =>
        Number(row.unrealized_pnl) >= 0 ? '#22c55e' : '#ef4444'
      ),
      borderRadius: 8,
      borderSkipped: false,
      maxBarThickness: 56,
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
        label: (context) => `PnL: ${Number(context.raw).toLocaleString()}`,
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
    },
  },
}
</script>
