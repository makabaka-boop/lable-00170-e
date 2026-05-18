import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Hero from '../views/Hero.vue'
import About from '../views/About.vue'
import Services from '../views/Services.vue'
import Products from '../views/Products.vue'
import Contact from '../views/Contact.vue'
import Messages from '../views/Messages.vue'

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

const isTokenValid = (token) => {
  if (!token) return false
  try {
    const parts = token.split('.')
    if (parts.length !== 3) return false
    const payload = JSON.parse(atob(parts[1].replace(/-/g, '+').replace(/_/g, '/')))
    if (payload.exp && payload.exp < Date.now() / 1000) return false
    return true
  } catch {
    return false
  }
}

const clearAuthData = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
}

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth !== false

  if (requiresAuth) {
    if (!isTokenValid(token)) {
      clearAuthData()
      next({ path: '/login', query: { redirect: to.fullPath } })
    } else {
      next()
    }
  } else if (to.path === '/login' && isTokenValid(token)) {
    next('/hero')
  } else {
    next()
  }
})

export default router
