
import { createRouter, createWebHistory } from 'vue-router'
import History from '../views/History.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import Dashboard from '../views/Dashboard.vue'
import ChangePassword from '../views/ChangePassword.vue'

import { apiRequest } from '../services/api'

const routes = [
  {
    path: '/',
    component: Login
  },
{path:'/history',
component:History,
meta:{requiresAuth:true}},
  {
    path: '/register',
    component: Register
  },
  {
    path: '/dashboard',
    component: Dashboard,
    meta: { requiresAuth: true }
  },
  {
    path: '/change-password',
    component: ChangePassword,
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach(async (to) => {
  if (to.meta.requiresAuth) {
    try {
      await apiRequest('/auth/me')
      return true
    } catch (error) {
      return '/'
    }
  }

  return true
})

export default router

