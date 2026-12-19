<template>
  <div>
    <h3>Chapter Manager</h3>
    <form @submit.prevent="saveChapter">
      <input v-model="form.name" placeholder="Chapter Name" />
      <select v-model="form.subject_id">
        <option v-for="s in subjects" :key="s.id" :value="s.id">{{ s.name }}</option>
      </select>
      <button>Save</button>
    </form>
    <ul>
      <li v-for="c in chapters" :key="c.id">{{ c.name }}</li>
    </ul>
  </div>
</template>

<script setup>
/* eslint-disable */
import { ref, onMounted } from "vue";
const chapters = ref([]);
const subjects = ref([]);
const form = ref({ name: "", subject_id: null });

onMounted(async () => {
  chapters.value = await (await fetch("/api/chapters")).json();
  subjects.value = await (await fetch("/api/subjects")).json();
});

async function saveChapter() {
  await fetch("/api/chapters", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(form.value),
  });
}
</script>
