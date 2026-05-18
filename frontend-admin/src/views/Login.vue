<template>
  <div class="login-container">
    <div class="login-background">
      <div class="blob blob-1"></div>
      <div class="blob blob-2"></div>
      <div class="blob blob-3"></div>
    </div>

    <div class="login-box">
      <div class="login-header">
        <div class="logo">
          <svg width="50" height="50" viewBox="0 0 40 40" fill="none">
            <rect width="40" height="40" rx="8" fill="#0066CC"/>
            <path d="M12 20L18 26L28 14" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <h1>富尔康管理系统</h1>
        </div>
        <p class="subtitle">专业的电子制造管理平台</p>
      </div>

      <el-form
        ref="formRef"
        :model="loginForm"
        :rules="rules"
        @keyup.enter="handleLogin"
        class="login-form"
      >
        <el-form-item prop="username">
          <el-input
            v-model="loginForm.username"
            placeholder="用户名"
            :prefix-icon="User"
            clearable
            @keyup.enter="handleLogin"
          />
        </el-form-item>

        <el-form-item prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="密码"
            :prefix-icon="Lock"
            clearable
            show-password
            @keyup.enter="handleLogin"
          />
        </el-form-item>


        <el-button
          type="primary"
          size="large"
          class="login-button"
          :loading="loading"
          @click="handleLogin"
        >
          登 录
        </el-button>
      </el-form>

      <div class="login-footer">
        <p>© 2024 四川富尔康电子科技有限公司</p>
        <p class="version">系统版本 v1.0.0</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock } from '@element-plus/icons-vue'
import axios from 'axios'
import { API_BASE_URL } from '../config'

const router = useRouter()
const formRef = ref()
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: '',
  remember: false
})

const rules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在3-20之间', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度在6-20之间', trigger: 'blur' }
  ]
}

const handleLogin = async () => {
  if (!formRef.value) return

  await formRef.value.validate(async (valid) => {
    if (!valid) return

    loading.value = true
    try {
      // 调用后端登录API
      const response = await axios.post(`${API_BASE_URL}/login`, {
        username: loginForm.username,
        password: loginForm.password
      })

      const { token, user } = response.data

      // 保存token到localStorage
      localStorage.setItem('token', token)
      localStorage.setItem('user', JSON.stringify(user))

      // 如果勾选了记住我，保存用户名
      if (loginForm.remember) {
        localStorage.setItem('rememberUsername', loginForm.username)
      } else {
        localStorage.removeItem('rememberUsername')
      }

      ElMessage.success('登录成功')

      // 跳转到首页
      router.push('/hero')
    } catch (error) {
      ElMessage.error(error.response?.data?.error || '登录失败，请检查用户名和密码')
    } finally {
      loading.value = false
    }
  })
}

const handleForgotPassword = () => {
  ElMessage.info('忘记密码功能开发中，请联系管理员')
}

// 页面加载时检查是否有保存的用户名
if (localStorage.getItem('rememberUsername')) {
  loginForm.username = localStorage.getItem('rememberUsername')
  loginForm.remember = true
}
</script>

<style lang="less" scoped>
.login-container {
  min-height: 100vh;
  min-height: 100dvh;
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #F8F9FA 0%, #E6F0FF 100%);
  position: relative;
  overflow: hidden;
  font-family: 'Poppins', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  padding: 20px;
  box-sizing: border-box;
}

.login-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  overflow: hidden;

  .blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(40px);
    opacity: 0.6;
  }

  .blob-1 {
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(0, 102, 204, 0.15) 0%, transparent 70%);
    top: -100px;
    right: -50px;
    animation: blobMove1 8s ease-in-out infinite;
  }

  .blob-2 {
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(0, 168, 232, 0.12) 0%, transparent 70%);
    bottom: -50px;
    left: 10%;
    animation: blobMove2 10s ease-in-out infinite;
  }

  .blob-3 {
    width: 250px;
    height: 250px;
    background: radial-gradient(circle, rgba(0, 102, 204, 0.08) 0%, transparent 70%);
    top: 50%;
    right: 10%;
    animation: blobMove3 12s ease-in-out infinite;
  }
}

@keyframes blobMove1 {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(30px, -30px); }
  66% { transform: translate(-20px, 20px); }
}

@keyframes blobMove2 {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(-30px, 30px); }
  66% { transform: translate(20px, -20px); }
}

@keyframes blobMove3 {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(20px, 20px); }
  66% { transform: translate(-30px, -30px); }
}

.login-box {
  background: white;
  border-radius: 16px;
  padding: 50px 40px;
  box-shadow: 0 20px 60px rgba(0, 102, 204, 0.15);
  width: 100%;
  max-width: 420px;
  z-index: 10;
  position: relative;
  animation: slideUp 0.6s ease-out;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.login-header {
  text-align: center;
  margin-bottom: 40px;

  .logo {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    margin-bottom: 16px;

    svg {
      transition: all 0.3s;
    }

    h1 {
      font-size: 24px;
      font-weight: 700;
      color: #0066CC;
      margin: 0;
    }
  }

  .subtitle {
    font-size: 14px;
    color: #666;
    margin: 0;
  }
}

.login-form {
  margin-bottom: 30px;

  :deep(.el-form-item) {
    margin-bottom: 20px;

    &:last-child {
      margin-bottom: 0;
    }
  }

  :deep(.el-input__wrapper) {
    background: #f5f7fa;
    border: 1px solid #e8e8e8;
    border-radius: 8px;

    &:hover {
      border-color: #0066CC;
    }
  }

  :deep(.el-input.is-focus .el-input__wrapper) {
    border-color: #0066CC;
    box-shadow: 0 0 0 2px rgba(0, 102, 204, 0.1);
  }

  :deep(.el-checkbox__label) {
    font-size: 14px;
    color: #666;
  }
}

.forgot-password {
  float: right;
  color: #0066CC;
  text-decoration: none;
  font-size: 14px;
  transition: all 0.3s;

  &:hover {
    color: #0052A3;
    text-decoration: underline;
  }
}

.login-button {
  width: 100%;
  height: 44px;
  font-size: 16px;
  font-weight: 600;
  border-radius: 8px;
  background: #0066CC;
  border: none;
  transition: all 0.3s;

  &:hover {
    background: #0052A3;
    box-shadow: 0 8px 24px rgba(0, 102, 204, 0.3);
  }

  &:active {
    transform: translateY(-2px);
  }
}

.login-footer {
  text-align: center;
  border-top: 1px solid #e8e8e8;
  padding-top: 20px;

  p {
    font-size: 12px;
    color: #999;
    margin: 4px 0;

    &.version {
      color: #bbb;
    }
  }
}

.login-info {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-top: 40px;
  z-index: 10;
  position: relative;
  width: 100%;
  max-width: 1200px;

  .info-card {
    background: rgba(255, 255, 255, 0.8);
    backdrop-filter: blur(10px);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    border: 1px solid rgba(255, 255, 255, 0.5);
    transition: all 0.3s;

    &:hover {
      transform: translateY(-4px);
      box-shadow: 0 8px 24px rgba(0, 102, 204, 0.15);
    }

    .info-icon {
      font-size: 32px;
      margin-bottom: 12px;
    }

    h3 {
      font-size: 16px;
      font-weight: 600;
      color: #0066CC;
      margin: 0 0 8px 0;
    }

    p {
      font-size: 12px;
      color: #666;
      margin: 0;
    }
  }
}

@media (max-width: 768px) {
  .login-container {
    padding: 20px;
  }

  .login-box {
    padding: 40px 30px;
    max-width: 100%;
  }

  .login-info {
    grid-template-columns: 1fr;
    margin-top: 30px;
  }

  .login-header {
    margin-bottom: 30px;

    .logo h1 {
      font-size: 20px;
    }
  }
}

@media (max-width: 480px) {
  .login-box {
    padding: 30px 20px;
  }

  .login-header {
    margin-bottom: 25px;

    .logo {
      gap: 8px;

      svg {
        width: 40px;
        height: 40px;
      }

      h1 {
        font-size: 18px;
      }
    }

    .subtitle {
      font-size: 12px;
    }
  }

  .login-form {
    margin-bottom: 20px;

    :deep(.el-form-item) {
      margin-bottom: 16px;
    }
  }

  .login-button {
    height: 40px;
    font-size: 14px;
  }

  .login-info {
    display: none;
  }
}
</style>
