<template>
  <div>
    <h3>Quiz Manager</h3>
    <form @submit.prevent="saveQuiz">
      <input v-model="form.title" placeholder="Quiz Title" />
      <select v-model="form.chapter_id">
        <option v-for="c in chapters" :key="c.id" :value="c.id">{{ c.name }}</option>
      </select>
      <button>Save</button>
    </form>
    <ul>
      <li v-for="q in quizzes" :key="q.id">{{ q.title }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from 'vue';
const quizzes = ref([]);
const chapters = ref([]);
const form = ref({ title: '', chapter_id: null });

onMounted(async () => {
  quizzes.value = await (await fetch('/api/quizzes')).json();
  chapters.value = await (await fetch('/api/chapters')).json();
});

async function saveQuiz() {
  await fetch('/api/quizzes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form.value)
  });
}
</script>
