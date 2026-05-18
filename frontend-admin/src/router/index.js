import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Hero from '../views/Hero.vue'
import About from '../views/About.vue'
import Services from '../views/Services.vue'
import Products from '../views/Products.vue'
import Contact from '../views/Contact.vue'
import Messages from '../views/Messages.vue'
import axios from 'axios'
import { API_BASE_URL } from '../config'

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

const verifyToken = async (token) => {
  try {
    const response = await axios.get(`${API_BASE_URL}/verify`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    return response.data.valid === true
  } catch (error) {
    return false
  }
}

// 路由守卫
router.beforeEach(async (to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth !== false

  if (requiresAuth) {
    if (!token) {
      next('/login')
      return
    }
    const isValid = await verifyToken(token)
    if (!isValid) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      next('/login')
      return
    }
    next()
  } else if (to.path === '/login' && token) {
    const isValid = await verifyToken(token)
    if (isValid) {
      next('/hero')
    } else {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      next()
    }
  } else {
    next()
  }
})

export default router
