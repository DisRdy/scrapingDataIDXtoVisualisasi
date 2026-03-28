<template>
  <div class="panel">
    <h3>Latest Financial Metrics</h3>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Metric</th>
            <th>Period</th>
            <th>Value</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in rows" :key="`${row.metric}-${row.period}`">
            <td>{{ row.metric }}</td>
            <td>{{ row.period }}</td>
            <td>{{ formatNumber(row.value) }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  rows: {
    type: Array,
    default: () => [],
  },
})

const formatNumber = (value) => Number(value ?? 0).toLocaleString()
</script>
