<template>
  <div>
    <h3>Question Manager</h3>
    <form @submit.prevent="saveQuestion">
      <input v-model="form.text" placeholder="Question" />
      <select v-model="form.quiz_id">
        <option v-for="q in quizzes" :key="q.id" :value="q.id">{{ q.title }}</option>
      </select>
      <button>Save</button>
    </form>
    <ul>
      <li v-for="q in questions" :key="q.id">{{ q.text }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from 'vue';
const questions = ref([]);
const quizzes = ref([]);
const form = ref({ text: '', quiz_id: null });

onMounted(async () => {
  questions.value = await (await fetch('/api/questions')).json();
  quizzes.value = await (await fetch('/api/quizzes')).json();
});

async function saveQuestion() {
  await fetch('/api/questions', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form.value)
  });
}
</script>
