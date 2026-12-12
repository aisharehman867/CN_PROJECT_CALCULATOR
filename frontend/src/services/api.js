
const API_URL = '/api/v1'

export async function apiRequest(endpoint, method = 'GET', data = null) {
  const options = {
    method: method,
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json'
    }
  }

  if (data !== null) {
    options.body = JSON.stringify(data)
  }

  const response = await fetch(API_URL + endpoint, options)

  const result = await response.json()

  if (!response.ok) {
    throw new Error(result.detail || result.message || 'Request failed')
  }

  return result
}

