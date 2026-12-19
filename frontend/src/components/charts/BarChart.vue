<!-- src/components/charts/BarChart.vue -->
<template>
  <div>
    <canvas ref="barChart"></canvas>
  </div>
</template>

<script setup>
/* eslint-disable */
import { onMounted, ref } from "vue";
import { Chart, registerables } from "chart.js";

Chart.register(...registerables);

const props = defineProps({
  chartData: {
    type: Object,
    required: true,
  },
  chartOptions: {
    type: Object,
    default: () => ({}),
  },
});

const barChart = ref(null);

onMounted(() => {
  new Chart(barChart.value, {
    type: "bar",
    data: props.chartData,
    options: props.chartOptions,
  });
});
</script>
