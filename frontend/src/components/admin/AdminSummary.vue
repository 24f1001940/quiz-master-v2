<template>
  <div class="summary">
    <div v-for="(value, key) in summary" :key="key" class="card">
      <h5>{{ key }}</h5>
      <p>{{ value }}</p>
    </div>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from 'vue';
const summary = ref({});

onMounted(async () => {
  const res = await fetch('/api/admin/summary');
  summary.value = await res.json();
});
</script>

<style scoped>
.summary {
  display: flex;
  gap: 1rem;
}
.card {
  background: #222;
  padding: 1rem;
  border-radius: 8px;
  color: white;
}
</style>
