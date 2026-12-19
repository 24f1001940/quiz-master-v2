<template>
  <div>
    <h3>Admin Charts</h3>
    <BarChart :data="chartData" />
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from 'vue';
import BarChart from '../charts/BarChart.vue';
const chartData = ref({ labels: [], datasets: [] });

onMounted(async () => {
  const res = await fetch('/api/admin/charts');
  chartData.value = await res.json();
});
</script>

<style scoped>
h3 { color: white; }
</style>