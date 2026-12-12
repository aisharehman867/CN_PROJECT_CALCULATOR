
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { apiRequest } from '../services/api'

const router = useRouter()

const currentPassword = ref('')
const newPassword = ref('')
const error = ref('')
const message = ref('')
const loading = ref(false)

async function changePassword() {
  error.value = ''
  message.value = ''
  loading.value = true

  try {
    const response = await apiRequest('/auth/change-password', 'POST', {
      current_password: currentPassword.value,
      new_password: newPassword.value
    })

    message.value = response.message || 'Password changed successfully!'

    currentPassword.value = ''
    newPassword.value = ''
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="password-page">
    <div class="password-box">
      <h1>CalcVault</h1>
      <h2>Change Password</h2>

      <form @submit.prevent="changePassword">
        <label>Current Password</label>
        <input
          v-model="currentPassword"
          type="password"
          placeholder="Enter current password"
          required
        />

        <label>New Password</label>
        <input
          v-model="newPassword"
          type="password"
          placeholder="Enter new password"
          required
        />

        <p v-if="error" class="error">{{ error }}</p>
        <p v-if="message" class="success">{{ message }}</p>

        <button type="submit" :disabled="loading">
          {{ loading ? 'Updating...' : 'Update Password' }}
        </button>
      </form>

      <button class="back-button" @click="router.push('/dashboard')">
        Back to Dashboard
      </button>
    </div>
  </div>
</template>

<style scoped>
.password-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f4f6fb;
  font-family: Arial, sans-serif;
}

.password-box {
  background: white;
  padding: 35px;
  width: 350px;
  border-radius: 10px;
  box-shadow: 0 4px 15px #0002;
}

h1, h2 {
  text-align: center;
  color: #202b45;
}

label {
  display: block;
  margin-top: 15px;
}

input {
  width: 100%;
  padding: 10px;
  margin-top: 6px;
  box-sizing: border-box;
}

button {
  width: 100%;
  padding: 12px;
  margin-top: 20px;
  background: #202b45;
  color: white;
  border: none;
  cursor: pointer;
}

.back-button {
  background: #64748b;
}

.error {
  color: red;
}

.success {
  color: green;
}
</style>

