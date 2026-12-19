<template>
  <div>
    <input v-model="query" placeholder="Search quizzes..." @input="searchQuizzes" />
    <ul>
      <li v-for="quiz in quizzes" :key="quiz.id">{{ quiz.title }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref } from 'vue';
const quizzes = ref([]);
const query = ref('');

async function searchQuizzes() {
  const res = await fetch(`/api/quizzes/search?q=${query.value}`);
  quizzes.value = await res.json();
}
</script>