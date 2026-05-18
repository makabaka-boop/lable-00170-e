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

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth !== false

  if (requiresAuth && !token) {
    // 需要认证但没有token，跳转到登录页
    next('/login')
  } else if (to.path === '/login' && token) {
    // 已登录但访问登录页，跳转到首页
    next('/hero')
  } else {
    next()
  }
})

export default router
