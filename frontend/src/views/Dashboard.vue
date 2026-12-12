
<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { apiRequest } from '../services/api'
import { calculateExpression } from '../services/calculator'

const router = useRouter()

const expression = ref('')
const result = ref('')
const error = ref('')
const message = ref('')
const angleMode = ref('DEG')
const memory = ref(0)

const buttons = [
  { id: 'mc', label: 'MC', value: 'MC', type: 'special' },
  { id: 'mr', label: 'MR', value: 'MR', type: 'special' },
  { id: 'mplus', label: 'M+', value: 'M+', type: 'special' },
  { id: 'mminus', label: 'M−', value: 'M-', type: 'special' },
  { id: 'ac', label: 'AC', value: 'AC', type: 'special' },

  { id: 'asin', label: 'sin⁻¹', value: 'asin(' },
  { id: 'acos', label: 'cos⁻¹', value: 'acos(' },
  { id: 'atan', label: 'tan⁻¹', value: 'atan(' },
  { id: 'open', label: '(', value: '(' },
  { id: 'close', label: ')', value: ')' },

  { id: 'sin', label: 'sin', value: 'sin(' },
  { id: 'cos', label: 'cos', value: 'cos(' },
  { id: 'tan', label: 'tan', value: 'tan(' },
  { id: 'sqrt', label: '√', value: 'sqrt(' },
  { id: 'root', label: 'ʸ√x', value: 'nthRoot(' },

  { id: 'log', label: 'log', value: 'log10(' },
  { id: 'ln', label: 'ln', value: 'log(' },
  { id: 'pi', label: 'π', value: 'pi' },
  { id: 'e', label: 'e', value: 'e' },
  { id: 'factorial', label: 'x!', value: '!' },

  { id: 'square', label: 'x²', value: '^2' },
  { id: 'power', label: 'xʸ', value: '^' },
  { id: 'tenpower', label: '10ˣ', value: '10^(' },
  { id: 'epower', label: 'eˣ', value: 'exp(' },
  { id: 'reciprocal', label: '1/x', value: '1/(' },

  { id: 'abs', label: '|x|', value: 'abs(' },
  { id: 'percent', label: '%', value: '/100' },
  { id: 'seven', label: '7', value: '7' },
  { id: 'eight', label: '8', value: '8' },
  { id: 'nine', label: '9', value: '9' },

  { id: 'divide', label: '÷', value: '/' },
  { id: 'four', label: '4', value: '4' },
  { id: 'five', label: '5', value: '5' },
  { id: 'six', label: '6', value: '6' },
  { id: 'multiply', label: '×', value: '*' },

  { id: 'one', label: '1', value: '1' },
  { id: 'two', label: '2', value: '2' },
  { id: 'three', label: '3', value: '3' },
  { id: 'minus', label: '−', value: '-' },
  { id: 'zero', label: '0', value: '0' },

  { id: 'dot', label: '.', value: '.' },
  { id: 'plus', label: '+', value: '+' },
  { id: 'del', label: 'DEL', value: 'DEL', type: 'special' },
  { id: 'equal', label: '=', value: '=', type: 'equal' }
]

function getCurrentValue() {
  if (!expression.value.trim()) {
    throw new Error('Enter a calculation first')
  }

  return Number(calculateExpression(expression.value, angleMode.value))
}

function press(value) {
  error.value = ''
  message.value = ''

  if (value === 'AC') {
    expression.value = ''
    result.value = ''
  } else if (value === 'DEL') {
    expression.value = expression.value.slice(0, -1)
  } else if (value === '=') {
    calculate()
  } else if (value === 'MC') {
    memory.value = 0
    message.value = 'Memory cleared'
  } else if (value === 'MR') {
    expression.value += String(memory.value)
  } else if (value === 'M+' || value === 'M-') {
    try {
      const current = getCurrentValue()
      memory.value += value === 'M+' ? current : -current
      message.value = 'Memory updated'
    } catch (err) {
      error.value = err.message
    }
  } else {
    expression.value += value
  }
}

async function calculate() {
  error.value = ''
  message.value = ''

  if (!expression.value.trim()) {
    error.value = 'Please enter a calculation'
    return
  }

  try {
    const answer = calculateExpression(expression.value, angleMode.value)
    result.value = answer

    try {
      const response = await apiRequest('/calculations/', 'POST', {
        title: 'Scientific Calculation',
        expression: expression.value,
        result: answer
      })

      message.value = response.message || 'Calculation saved successfully'
    } catch (saveError) {
      error.value = 'Answer calculated, but history could not be saved: ' + saveError.message
    }
  } catch (err) {
    result.value = ''
    error.value = err.message
  }
}

function toggleAngleMode() {
  angleMode.value = angleMode.value === 'DEG' ? 'RAD' : 'DEG'
}

async function logout() {
  try {
    await apiRequest('/auth/logout', 'POST')
    router.push('/')
  } catch (err) {
    error.value = err.message
  }
}

onMounted(() => {})
</script>

<template>
  <div class="dashboard">
    <header>
      <div>
        <h1>CalcVault</h1>
        <p>Scientific Calculator</p>
      </div>

      <div class="header-buttons">
        <button @click="router.push('/history')">History</button>
        <button @click="router.push('/change-password')">Change Password</button>
        <button @click="logout">Logout</button>
      </div>
    </header>

    <main>
      <h2>Scientific Calculator</h2>
      <p class="subtitle">Calculate, save and manage your history.</p>

      <section class="calculator">
        <div class="mode-row">
          <span>Angle mode</span>
          <button class="mode-button" @click="toggleAngleMode">
            {{ angleMode }}
          </button>
        </div>

        <div class="display">
          <p>Expression</p>
          <div class="expression">{{ expression || '0' }}</div>
          <p>Result</p>
          <div class="result">{{ result || '0' }}</div>
          <small>Memory: {{ memory }}</small>
        </div>

        <div class="buttons">
          <button
            v-for="button in buttons"
            :key="button.id"
            :class="button.type || 'normal'"
            @click="press(button.value)"
          >
            {{ button.label }}
          </button>
        </div>
      </section>

      <p v-if="error" class="error">{{ error }}</p>
      <p v-if="message" class="success">{{ message }}</p>
    </main>
  </div>
</template>

<style scoped>
.dashboard {
  min-height: 100vh;
  background: #f4f6fb;
  color: #202b45;
  font-family: Arial, sans-serif;
}

header {
  background: #202b45;
  color: white;
  padding: 18px 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

header h1, header p {
  margin: 5px;
}

header p {
  color: #cbd5e1;
}

.header-buttons {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

main {
  max-width: 850px;
  margin: auto;
  padding: 25px 15px;
}

h2, .subtitle {
  text-align: center;
}

.subtitle {
  color: #64748b;
}

.calculator {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 4px 15px #0002;
}

.mode-row {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}

.mode-button {
  background: #405273;
  color: white;
  font-weight: bold;
}

.display {
  background: #202b45;
  color: white;
  padding: 18px;
  border-radius: 8px;
  text-align: right;
  margin-bottom: 15px;
  overflow-wrap: anywhere;
}

.display p {
  color: #cbd5e1;
  font-size: 12px;
}

.expression {
  font-size: 22px;
  min-height: 30px;
}

.result {
  font-size: 30px;
  font-weight: bold;
  min-height: 40px;
}

.display small {
  color: #cbd5e1;
}

.buttons {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 9px;
}

button {
  padding: 13px 5px;
  border: none;
  border-radius: 7px;
  background: #e8edf5;
  color: #202b45;
  font-size: 15px;
  cursor: pointer;
  overflow-wrap: anywhere;
}

button:hover {
  background: #d1dbea;
}

button.special {
  background: #f3c96b;
}

button.equal {
  background: #202b45;
  color: white;
}

.header-buttons button {
  background: #405273;
  color: white;
  font-size: 13px;
}

.error {
  color: red;
}

.success {
  color: green;
  text-align: center;
}

@media (max-width: 500px) {
  .buttons {
    grid-template-columns: repeat(4, 1fr);
  }
}
</style>

