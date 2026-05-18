<template>
  <div v-if="isLoginPage" class="login-page-wrapper">
    <router-view />
  </div>
  <div v-else class="admin-container">
    <el-container>
      <el-aside width="250px" class="admin-aside">
        <div class="logo">
          <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
            <rect width="40" height="40" rx="8" fill="#0066CC"/>
            <path d="M12 20L18 26L28 14" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>富尔康管理系统</span>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="admin-menu"
          @select="handleMenuSelect"
        >
          <el-menu-item index="hero">
            <span> 首页Banner</span>
          </el-menu-item>
          <el-menu-item index="about">
            <span> 关于我们</span>
          </el-menu-item>
          <el-menu-item index="services">
            <span> 服务管理</span>
          </el-menu-item>
          <el-menu-item index="products">
            <span> 产品管理</span>
          </el-menu-item>
          <el-menu-item index="contact">
            <span> 联系信息</span>
          </el-menu-item>
          <el-menu-item index="messages">
            <span>咨询消息</span>
          </el-menu-item>
        </el-menu>
      </el-aside>

      <el-container class="admin-main">
        <el-header class="admin-header">
          <div class="header-left">
            <el-breadcrumb :separator-icon="ArrowRight">
              <el-breadcrumb-item to="/hero">首页</el-breadcrumb-item>
              <el-breadcrumb-item v-if="currentPageName">{{ currentPageName }}</el-breadcrumb-item>
            </el-breadcrumb>
          </div>
          <div class="header-right">
            <el-dropdown>
              <span class="user-info">
                {{ currentUser.username }} <el-icon class="is-icon"><arrow-down /></el-icon>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </el-header>

        <el-main class="admin-content">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ArrowDown, ArrowRight } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()
const route = useRoute()
const activeMenu = ref('hero')
const currentUser = reactive({
  username: 'Admin'
})

// 页面名称映射
const pageNameMap = {
  'hero': '首页Banner',
  'about': '关于我们',
  'services': '服务管理',
  'products': '产品管理',
  'contact': '联系信息',
  'messages': '咨询消息'
}

// 当前页面名称
const currentPageName = computed(() => {
  const path = route.path.replace('/admin/', '').replace('/', '')
  return pageNameMap[path] || ''
})

// 判断是否在登录页
const isLoginPage = computed(() => {
  return route.path === '/login'
})

// 监听路由变化，更新菜单选中状态
watch(() => route.path, (newPath) => {
  const path = newPath.replace('/admin/', '').replace('/', '')
  if (pageNameMap[path]) {
    activeMenu.value = path
  }
}, { immediate: true })

const handleMenuSelect = (key) => {
  activeMenu.value = key
  router.push(`/${key}`)
}

const handleLogout = () => {
  ElMessageBox.confirm('确定要退出登录吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    // 清除token和用户信息
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    ElMessage.success('已退出登录')
    // 跳转到登录页
    router.push('/login')
  }).catch(() => {})
}

onMounted(() => {
  // 从localStorage获取用户信息
  const userStr = localStorage.getItem('user')
  if (userStr) {
    try {
      const user = JSON.parse(userStr)
      currentUser.username = user.username
    } catch (e) {
      console.error('Failed to parse user info')
    }
  }
})
</script>

<style lang="less" scoped>
.admin-container {
  height: 100vh;
  background: #f5f7fa;

  :deep(.el-container) {
    height: 100%;
  }

  :deep(.el-aside) {
    background: #fff;
    border-right: 1px solid #e8e8e8;
    overflow-y: auto;

    .logo {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 0 20px;
      height: 60px;
      border-bottom: 1px solid #e8e8e8;
      font-weight: 700;
      color: #0066CC;
      font-size: 14px;
    }

    .admin-menu {
      border: none;

      :deep(.el-menu-item) {
        height: 50px;
        line-height: 50px;
        color: #666;
        font-size: 14px;

        &:hover {
          background: #f5f7fa !important;
          color: #0066CC;
        }

        &.is-active {
          background: #e6f0ff !important;
          color: #0066CC;
          border-right: 3px solid #0066CC;
        }
      }
    }
  }

  :deep(.el-header) {
    background: #fff;
    border-bottom: 1px solid #e8e8e8;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 30px;

    .header-left {
      display: flex;
      align-items: center;

      :deep(.el-breadcrumb__inner) {
        color: #666;
        font-size: 13px;

        &:hover {
          color: #0066CC;
        }
      }

      :deep(.el-breadcrumb__separator) {
        color: #bbb;
      }
    }

    .header-right {
      display: flex;
      align-items: center;
      gap: 20px;

      .user-info {
        cursor: pointer;
        color: #333;
        font-size: 14px;
        display: flex;
        align-items: center;
        gap: 8px;

        &:hover {
          color: #0066CC;
        }
      }
    }
  }

  .breadcrumb-wrapper {
    background: #fff;
    padding: 12px 30px;
    border-bottom: 1px solid #e8e8e8;

    :deep(.el-breadcrumb__inner) {
      color: #666;
      font-size: 13px;

      &:hover {
        color: #0066CC;
      }
    }

    :deep(.el-breadcrumb__separator) {
      color: #bbb;
    }
  }

  :deep(.el-main) {
    padding: 30px;
    background: #f5f7fa;
    overflow-y: auto;
  }
}
</style>

.login-page-wrapper {
  width: 100%;
  height: 100vh;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0;
  padding: 0;
  overflow: hidden;
}
