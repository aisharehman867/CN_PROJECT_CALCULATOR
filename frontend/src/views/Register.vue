
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { apiRequest } from '../services/api'

const router = useRouter()

const email = ref('')
const password = ref('')
const phone = ref('')
const error = ref('')
const message = ref('')
const loading = ref(false)

async function register() {
  error.value = ''
  message.value = ''
  loading.value = true

  try {
    const result = await apiRequest('/auth/register', 'POST', {
      email: email.value,
      password: password.value,
      phone: phone.value
    })

    message.value = result.message || 'Registration successful!'
    setTimeout(() => router.push('/'), 1500)
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="register-page">
    <div class="register-box">
      <h1>CalcVault</h1>
      <p>Create your secure account</p>

      <h2>Register</h2>

      <form @submit.prevent="register">
        <label>Email</label>
        <input v-model="email" type="email"
          placeholder="Enter your email" required />

        <label>Password</label>
        <input v-model="password" type="password"
          placeholder="Create a password" required />

        <label>Phone</label>
        <input v-model="phone" type="tel"
          placeholder="Enter your phone number" required />

        <p v-if="error" class="error">{{ error }}</p>
        <p v-if="message" class="success">{{ message }}</p>

        <button type="submit" :disabled="loading">
          {{ loading ? 'Registering...' : 'Create Account' }}
        </button>
      </form>

      <p>Already have an account?
        <router-link to="/">Login</router-link>
      </p>
    </div>
  </div>
</template>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f4f6fb;
  font-family: Arial, sans-serif;
}

.register-box {
  background: white;
  padding: 35px;
  width: 350px;
  border-radius: 10px;
  box-shadow: 0 4px 15px #0002;
}

h1, h2, p {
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

.error {
  color: red;
}

.success {
  color: green;
}
</style>

