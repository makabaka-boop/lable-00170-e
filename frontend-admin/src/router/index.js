import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Hero from '../views/Hero.vue'
import About from '../views/About.vue'
import Services from '../views/Services.vue'
import Products from '../views/Products.vue'
import Contact from '../views/Contact.vue'
import Messages from '../views/Messages.vue'
import { API_BASE_URL } from '../config'
import axios from 'axios'

const routes = [
  {
    path: '/login',
    component: Login,
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    redirect: '/hero'
  },
  {
    path: '/hero',
    component: Hero,
    meta: { requiresAuth: true }
  },
  {
    path: '/about',
    component: About,
    meta: { requiresAuth: true }
  },
  {
    path: '/services',
    component: Services,
    meta: { requiresAuth: true }
  },
  {
    path: '/products',
    component: Products,
    meta: { requiresAuth: true }
  },
  {
    path: '/contact',
    component: Contact,
    meta: { requiresAuth: true }
  },
  {
    path: '/messages',
    component: Messages,
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

let authValidationPromise = null

const validateToken = async () => {
  const token = localStorage.getItem('token')
  if (!token) return false
  if (authValidationPromise) return authValidationPromise
  authValidationPromise = (async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/auth/me`, {
        headers: { Authorization: `Bearer ${token}` }
      })
      return !!response.data && !!response.data.username
    } catch (e) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      return false
    } finally {
      setTimeout(() => { authValidationPromise = null }, 1000)
    }
  })()
  return authValidationPromise
}

// 路由守卫
router.beforeEach(async (to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth !== false

  if (requiresAuth) {
    if (!token) {
      next({ path: '/login', query: { redirect: to.fullPath } })
      return
    }
    const valid = await validateToken()
    if (!valid) {
      next({ path: '/login', query: { redirect: to.fullPath } })
      return
    }
  }

  if (to.path === '/login' && token) {
    const valid = await validateToken()
    if (valid) {
      next('/hero')
      return
    }
  }

  next()
})

export default router
