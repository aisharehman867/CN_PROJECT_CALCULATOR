
<script setup>
import { ref, onMounted } from 'vue'
import { apiRequest } from '../services/api'

const records = ref([])
const error = ref('')
const message = ref('')

async function loadRecords() {
  try {
    const response = await apiRequest('/calculations/')
    records.value = response.data
  } catch (err) {
    error.value = err.message
  }
}

async function deleteCalculation(id) {
  try {
    await apiRequest('/calculations/' + id, 'DELETE')
    message.value = 'Calculation deleted successfully'
    await loadRecords()
  } catch (err) {
    error.value = err.message
  }
}

onMounted(loadRecords)
</script>

<template>
  <div class="history-page">
    <header>
      <h1>CalcVault</h1>
      <nav>
        <router-link to="/dashboard">Calculator</router-link>
        <router-link to="/history">History</router-link>
        <router-link to="/change-password">Change Password</router-link>
      </nav>
    </header>

    <main>
      <h2>Calculation History</h2>
      <p class="subtitle">Your saved scientific calculations</p>

      <p v-if="message" class="success">{{ message }}</p>
      <p v-if="error" class="error">{{ error }}</p>

      <p v-if="records.length === 0" class="empty">
        No saved calculations yet.
      </p>

      <div v-for="record in records" :key="record.id" class="record">
        <div>
          <h3>{{ record.expression }}</h3>
          <p>Result: <strong>{{ record.result }}</strong></p>
          <small v-if="record.created_at">
            {{ new Date(record.created_at).toLocaleString() }}
          </small>
        </div>

        <button @click="deleteCalculation(record.id)">
          Delete
        </button>
      </div>
    </main>
  </div>
</template>

<style scoped>
.history-page {
  min-height: 100vh;
  background: #f4f6fb;
  color: #202b45;
  font-family: Arial, sans-serif;
}

header {
  background: #202b45;
  color: white;
  padding: 20px 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 15px;
}

header h1 {
  margin: 0;
}

nav {
  display: flex;
  gap: 18px;
  flex-wrap: wrap;
}

nav a {
  color: white;
  text-decoration: none;
}

nav a:hover {
  text-decoration: underline;
}

main {
  max-width: 750px;
  margin: auto;
  padding: 30px 15px;
}

h2, .subtitle {
  text-align: center;
}

.subtitle {
  color: #64748b;
}

.record {
  background: white;
  padding: 18px;
  margin-top: 15px;
  border-radius: 9px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  box-shadow: 0 3px 10px #0001;
}

.record h3 {
  overflow-wrap: anywhere;
}

.record p {
  margin-bottom: 8px;
}

.record small {
  color: #64748b;
}

button {
  background: #dc5252;
  color: white;
  border: none;
  border-radius: 6px;
  padding: 10px 16px;
  cursor: pointer;
}

.empty {
  text-align: center;
  margin-top: 35px;
}

.success {
  color: green;
  text-align: center;
}

.error {
  color: red;
  text-align: center;
}

@media (max-width: 500px) {
  .record {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>

