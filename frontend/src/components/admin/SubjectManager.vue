<template>
  <div>
    <h3>Subject Manager</h3>
    <form @submit.prevent="saveSubject">
      <input v-model="form.name" placeholder="Subject Name" />
      <button>Save</button>
    </form>
    <ul>
      <li v-for="s in subjects" :key="s.id">{{ s.name }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from 'vue';
const subjects = ref([]);
const form = ref({ name: '' });

onMounted(async () => {
  subjects.value = await (await fetch('/api/subjects')).json();
});

async function saveSubject() {
  await fetch('/api/subjects', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form.value)
  });
}
</script>