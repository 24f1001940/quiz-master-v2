<template>
  <div>
    <input v-model="query" placeholder="Search users..." @input="searchUsers" />
    <ul>
      <li v-for="user in users" :key="user.id">{{ user.email }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref } from 'vue';
const users = ref([]);
const query = ref('');

async function searchUsers() {
  const res = await fetch(`/api/users/search?q=${query.value}`);
  users.value = await res.json();
}
</script>